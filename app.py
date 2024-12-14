from poker_bot_final.all_steps_with_coordinates_laptop_only.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import FlopTurnRiver
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_3_stack_sizes.my_stack import get_stack_sizes
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_5_how_muchbet_and_in_pot.pot_size_and_action_behind import PotSizeAndActionBehindMe
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_6_number_of_players_in_pot.num_of_players_in_pot import PlayersLeftInPot
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards import TheFlop, TheTurn, TheRiver
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_9_plaque_detection.plaque_detection import get_plaques
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_pre_flop import RunPreFlop, ShouldWePlayThisPreFlopHand
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision

from poker_bot_final.CLICKING import click_fold_call_bet
from poker_bot_final.get_static_info_pre_flop import RunFirstOneTime
import os


ftr = FlopTurnRiver()
rfot = RunFirstOneTime()
is_it_my_turn_to_act = IsItMyTurnToAct()
plip = PlayersLeftInPot()
import time
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


def calculate_no_players_to_act(fold_tracker, my_position):
    """Simply calcs how many plyrs to act ahead of me."""
    # Gather positions between me and button
    if my_position == 6:
        return 0
    players_to_act_ahead_of_me = 0
    positions_between_me_and_button = [i for i in range(my_position+1, 7)]
    # Check if those positions have folded
    for position in positions_between_me_and_button:
        if not fold_tracker[position]:
            players_to_act_ahead_of_me += 1
    return players_to_act_ahead_of_me


def am_i_in_position_to_bettor_calculator(player_plaques, my_position=None):
    """
    To calculate this, I need to check between me and the button, going backwards
    if there is an orange, if there is then I am IP to the person betting
    otherwise I am OOP.
    """
    if my_position == 6:
        return True  # I am in position to everyone
    players_between_the_button_to_me = [pos for pos in range(my_position+1, 7)]
    for player in players_between_the_button_to_me:
        if player_plaques[player] == 'orange':
            return False
    return True


def my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size, my_position=None):
    """
    V IMPORTANT TO NOTE:
    If it has NOT been three bet, then calculate my_SPR as my_stack divided by pot.
    If it has been three-bet then calculate it as my_stack divided by pot * 4.

    I make a distinction between my_SPR and my_SPR_before_betting.
    In a lot of cases I code that if my_SPR <= 1 and I have anything then just get it in.
    But let's say an early position bet and there are 5 callers, my_SPR would be very low.
    So I want to use my_SPR_before_betting.
    The former is used more for pot odds calculation.
    """
    if has_it_been_three_bet:
        return (stack_tracker[my_position] / (pot_size * 4)), (stack_tracker[my_position] / pot_size)
    else:
        return (stack_tracker[my_position] / pot_size), (stack_tracker[my_position] / pot_size)


def are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                   pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
                                   street_we_are_on, check_raise_hand_condition, my_position=False):
    """
    Calculations below on when to check-raise
    (To guide this calculation, I want to check-raise in any scenario, where after I've check raised,
    if opponent calls, on the next street they have no more than 1/2 of the pot).

     If pot is 1He bets I CR to 4, there is 9 in the middle
     So on the next street if he has 4.5 that’s Half the stack.
     So he would have had 13.5

     If I bet 1 and he calls, pot is 3 On next street he would need 1.5 to have Half the pot in his stack
     And on prev street he would need to have 2.5

     In conclusion of the above, I should check-raise if 2.5 < his_stack < 13.5 Anything else BET.

     CAVEAT;
     - ON THE FLOP, you would want the above, but such that if you bet the TURN full pot (since you're OOP)
     then opponent has no more than 1/2 their stack in the pot

     If pot is 1 He bets I CR to 4, there is 9 in the middle
     If I pot 9 there is 27 in the middle and if he has 13.5 in his stack that’s half the pot
     So he would have had to start out with 27 + 13.5 = 40.5***

     - ON THE TURN, do exactly as calculated higher up.
    """
    if not check_raise_hand_condition:
        # means my hand isn't strong enough or isn't a hand I want to check-raise get it in with.
        return False
    if not no_players_to_act_ahead_of_me:
        return False
    if guy_to_right_bet_size:
        # if someone behind me bets, I am just three-betting if I have strong hand
        # so check raise does not apply here.
        # ACTUALLY, IF YOU GO FOR CHECK RAISE THE COMPUTER WILL UNDERSTAND IT THE SAME AS A BET,
        # BUT THAT'S OKAY BECAUSE IN click_fold_call_bet I WILL BET/RAISE IF THIS FUNCTION HERE RETURNS FALSE
        # AND THE ACTION ON ME IS TO BET.
        return False

    pos_of_players_ahead_of_me = []
    pos_of_players_ahead_of_me_not_folded = []
    if my_position != 6:
        pos_of_players_ahead_of_me = [pos for pos in range(my_position+1, 7)]
    for pos in pos_of_players_ahead_of_me:
        if not fold_tracker[pos]:
            pos_of_players_ahead_of_me_not_folded.append(pos)
    if not pos_of_players_ahead_of_me_not_folded:
        return False

    if street_we_are_on == 'turn' and 2.5 < my_SPR < 13.5:
        return True
    if street_we_are_on == 'flop':  # if SPR is high I would still check raise? Yes I believe so.
        return True                 # idea of check raising on flop is to get as much in the pot as possible.

    return False


def go_to_the_right_street(action, street_we_are_on, extra_information,
                           my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                           my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           AMHOF, AMHOT, AMHOR):

    if street_we_are_on == 'pre_flop_play':
        print('Running analysis pre_flop to see what action to take')
        logger.info('Running analysis pre_flop to see what action to take')
        action, extra_information = run_this_on_pre_flop_app_dot_py(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2)

    elif street_we_are_on == 'on_flop':
        print('Running analysis on_flop to see what action to take')
        logger.info('Running analysis on_flop to see what action to take')
        action, extra_information = run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
                                                                    my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                    hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                    )
    elif street_we_are_on == 'on_turn':
        print('Running analysis on_turn to see what action to take')
        logger.info('Running analysis on_turn to see what action to take')
        if not AMHOT:
            print('broke in app.py like 100 running turn analysis without filling in my turn hand ratings??? ')
        action, extra_information = run_this_on_the_turn_app_dot_py(extra_information, AMHOF, AMHOT,
                                                                    my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                    hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                    )
    elif street_we_are_on == 'on_river':
        print('Running analysis on_river to see what action to take')
        logger.info('Running analysis on_river to see what action to take')
        # Note signature of run_this_on_the_river_app_dot_py is different from flop and turn, don't go change it.
        action, extra_information = run_this_on_the_river_app_dot_py(extra_information, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                                     AMHOF, AMHOT, AMHOR, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                     hand_ratings_board1_summary, hand_ratings_board2_summary)
    print(f'my action on {street_we_are_on} is {action}')
    return action, extra_information


def run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
    RPF = RunPreFlop(my_position, num_list, suit_list, big_blind)
    player_plaques = get_plaques(my_position)  # dictionary of player position to their color of plaque
    has_it_been_three_bet = True if sum(colour=='orange' for colour in player_plaques.values()) >= 2 else False
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques)
    action_pre_flop, extra_information = RPF.pre_flop_action(does_my_hand_meet_5k_strat,
                                                             extra_pre_flop_hands_to_play, has_it_been_three_bet)
    click_fold_call_bet(action_pre_flop, 100)  # we don't use second argument in pre_flop (my_SPR_before_any_betting)

    # Available for me to use on future streets:
    # extra_information['i_bet_pre_flop']
    # extra_information['opp_bet_pre_flop']
    # extra_information['limped_pre_flop']

    return action_pre_flop, extra_information


def run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
                                    my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                    my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                    hand_ratings_board1_summary, hand_ratings_board2_summary):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size(big_blind)
    total_pot_including_bets = PSABM.total_bet_amount_under_pot()
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    player_plaques = get_plaques(my_position)  # dictionary of player position to their color of plaque
    guy_to_right_bet_size = pot_size if any(colour == 'orange' for colour in player_plaques.values()) else 0
    has_it_been_three_bet = True if sum(colour in ('orange', 'pink') for colour in player_plaques.values()) >= 2 else False
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques)
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    my_SPR, my_SPR_before_any_betting = my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size)
    print(f'stack_tracker looks like: {stack_tracker}')
    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)

    AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)

    action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                            my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                            my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet)
    # Consider check-raise condition
    check_raise_conditions_met = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                                pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
                                                                'flop', check_raise_hand_condition)
    click_fold_call_bet(action_on_flop, my_SPR_before_any_betting, check_raise_conditions_met=check_raise_conditions_met)

    extra_information['my_on_flop_action'] = action_on_flop
    extra_information['i_bet_on_flop'] = True if action_on_flop == 'BET' else False
    extra_information['opp_bet_on_flop'] = True if (guy_to_right_bet_size and action_on_flop == 'CALL') else False
    extra_information['checked_on_flop'] = True if (not guy_to_right_bet_size and action_on_flop == 'CALL') else False
    return action_on_flop, extra_information


def run_this_on_the_turn_app_dot_py(extra_information, AMHOF, AMHOT,
                                    my_hand_rating_made_on_turn1, my_hand_rating_made_on_turn2,
                                    my_hand_rating_draw_on_turn1, my_hand_rating_draw_on_turn2,
                                    hand_ratings_turn1_summary, hand_ratings_turn2_summary):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size(big_blind)
    player_plaques = get_plaques(my_position)  # dictionary of player position to their color of plaque
    guy_to_right_bet_size = pot_size if any(colour == 'orange' for colour in player_plaques.values()) else 0
    has_it_been_three_bet = True if sum(colour in ('orange', 'pink') for colour in player_plaques.values()) >= 2 else False
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques)
    total_pot_including_bets = PSABM.total_bet_amount_under_pot()
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    my_SPR, my_SPR_before_any_betting = my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size)
    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)
    ATD = AnalyseTurnDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
    action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(my_hand_rating_made_on_turn1, my_hand_rating_made_on_turn2,
                                                              my_hand_rating_draw_on_turn1, my_hand_rating_draw_on_turn2,
                                                              hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                              extra_information, AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting,
                                                              no_players_to_act_ahead_of_me, guy_to_right_bet_size,
                                                              has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor)

    # Add check raise check here
    check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                   pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
                                   'turn', check_raise_hand_condition)

    click_fold_call_bet(action_on_turn, check_raise_conditions=check_raise_conditions, guy_to_right_bet_size=guy_to_right_bet_size)

    extra_information['i_bet_on_turn'] = True if action_on_turn == 'BET' else False
    extra_information['opp_bet_on_turn'] = True if guy_to_right_bet_size else False
    extra_information['checked_on_turn'] = True if not guy_to_right_bet_size and action_on_turn == 'CALL' else False
    return action_on_turn, extra_information


def run_this_on_the_river_app_dot_py(extra_information, river1, river2, AMHOF, AMHOT, AMHOR,
                                     my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                     hand_ratings_river1_summary, hand_ratings_river2_summary):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size(big_blind)
    player_plaques = get_plaques(my_position)  # dictionary of player position to their color of plaque
    guy_to_right_bet_size = pot_size if any(colour == 'orange' for colour in player_plaques.values()) else 0
    has_it_been_three_bet = True if sum(colour in ('orange', 'pink') for colour in player_plaques.values()) >= 2 else False
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques)
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    my_SPR, my_SPR_before_any_betting = my_SPR_calculator(stack_tracker, has_it_been_three_bet, pot_size)
    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)

    ARD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)

    # exploiting inside the analyse function because my hand rating is computed in there
    action_on_river, check_raise_hand_condition = ARD.analyse_my_hand_against_river(fold_tracker, my_position,
                                                        guy_to_right_bet_size, extra_information,
                                                        AMHOF, AMHOT, AMHOR,
                                                        no_players_to_act_ahead_of_me,
                                                        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                        hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                        has_it_been_three_bet, no_players_in_pot,
                                                        my_SPR, my_SPR_before_any_betting)

    # Add check raise check here
    check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                   pot_size, my_SPR, stack_tracker, guy_to_right_bet_size,
                                   'river', check_raise_hand_condition)

    click_fold_call_bet(action_on_river, check_raise_conditions, guy_to_right_bet_size)
    extra_information['my_on_river_action'] = action_on_river
    return action_on_river, extra_information


def fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR,
                                           my_hand_rating_made_on_board1={}, my_hand_rating_made_on_board2={},
                                           my_hand_rating_draw_on_board1={}, my_hand_rating_draw_on_board2={},
                                           hand_ratings_board1_summary={}, hand_ratings_board2_summary={},
                                           response_to_three_bet=None, flop_turn_river_cards_board_1=None,
                                           flop_turn_river_cards_board_2=None,
                                           misdetected_board=False,
                                           my_position=None, num_list=[], suit_list=[]):
    """
    Fill my hand rating before it is my turn to act - I only need to know what is on the flop, turn or river
    to fill this in.
    """

    street_we_are_on = ftr.determine_on_what_street()
    streets_completed[street_we_are_on] = True
    print(f'Filling in my hand_rating strength on street {street_we_are_on}')
    logger.info(f'Filling in my hand_rating strength on street {street_we_are_on}')

    if street_we_are_on == 'pre_flop_play':
        breakpoint()
        SWPTPFH = ShouldWePlayThisPreFlopHand(my_position, num_list, suit_list)
        my_hand_rating_made_on_board1 = SWPTPFH.does_my_hand_meet_5k_strat()
        my_hand_rating_made_on_board2 = SWPTPFH.extra_pre_flop_hands_to_play()
        if not my_hand_rating_made_on_board1 and not my_hand_rating_made_on_board2:
            print('5k strat nor extra hand qualified will check fold this pre_flop hand')
            logger.info('5k strat nor extra hand qualified will check fold this pre_flop hand')

    elif street_we_are_on == 'on_flop':
        TF = TheFlop()
        flop1, flop2, misdetected_board = TF.organise_flop()
        if not misdetected_board:
            AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)

            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = flop1, flop2

    elif street_we_are_on == 'on_turn':
        TT = TheTurn()
        turn1, turn2, misdetected_board = TT.organise_turn()
        if not misdetected_board:
            AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()

            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = turn1, turn2

    elif street_we_are_on == 'on_river':
        # N.B. for the river I just 'set up' what I have, I don't actually fill in strength of my hands.
        # I also generate what the two river cards are of course.
        # Keep in mind this is done before it is my turn to act in most cases.
        TR = TheRiver()
        river1, river2, misdetected_board = TR.organise_river()
        if not misdetected_board:
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = river1, river2
            AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOR.my_hand_ratings_on_both_rivers()

    return my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
           hand_ratings_board1_summary, hand_ratings_board2_summary, \
           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, streets_completed, misdetected_board, \
           AMHOF, AMHOT, AMHOR


def analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                           my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           street_to_num_mapper, AMHOF, AMHOT, AMHOR):

    latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])
    if street_to_num_mapper[street_we_are_on] < latest_street:
        print('we are in a previous street to latest street, i.e a new hand so FOLD and move to new hand')
        logger.info('we are in a previous street to latest street, i.e a new hand so FOLD and move to new hand')
        return 'FOLD', extra_information
    while streets_completed[street_we_are_on]:
        if is_it_my_turn_to_act.is_it_my_turn_to_act():
            street_we_are_on = ftr.determine_on_what_street()
            if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
                print(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
                logger.info(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
                break
            # if it is my turn to act, it means I acted and someone bet or raised ahead of me, so it is my turn again.
            action, extra_information = go_to_the_right_street(action, street_we_are_on, extra_information,
                                                               my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                               my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                               hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                               flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                               AMHOF, AMHOT, AMHOR)
            # DO NOT remove sleep, otherwise it detects my turn twice when it's supposed to do it once because of speed of while loop
            time.sleep(2)
            if action == 'FOLD':
                click_fold_call_bet('FOLD', False)
                break
            street_we_are_on = ftr.determine_on_what_street()
            latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])
            if street_to_num_mapper[street_we_are_on] < latest_street:
                print('we are in a previous street then the latest one, i.e. new hand so FOLD and move to next hand')
                logger.info('we are in a previous street then the latest one, i.e. new hand so FOLD and move to next hand')
                return 'FOLD', extra_information
        street_we_are_on = ftr.determine_on_what_street()
        if not streets_completed[street_we_are_on]:
            print(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
            logger.info(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
            break
    street_we_are_on = ftr.determine_on_what_street()
    if street_to_num_mapper[street_we_are_on] < latest_street:
        print('we are in a previous street then the latest one, i.e. new hand so FOLD and move to next hand')
        logger.info(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
        return 'FOLD', extra_information

    return action, extra_information


def check_pre_flop_edge_case():
    """
    There are two edge case pre_flop:
    1) I am in the big blind and everyone folds, then it moves to the next hand, my bot
    doesn't detect this correctly and will stay the previous hand, and use information
    from previous hand - which is clearly wrong.
    2) If I raise pre_flop and everyone folds, this is also not detected by the bot,
    since I use previous streets to detect if we are in the new hand, and there is no previous
    street before pre_flop!

    Solution: All I need to do is to check that if 1) I am pre_flop 2) my_turn_to_act,
    then check something easy, like the button position.
    If it is the same, then proceed, but if it is different, break out of current hand!
    """
    if my_pos_in_current_hand != rfot.take_ss_and_determine_position():
        return True
    print('pre_flop edge case checked and it is NOT an edge case')
    logger.info('pre_flop edge case checked and it is NOT an edge case')
    return False


def run_new_hand():
    # Our hand should be live here
    extra_information = dict()
    streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True}
    my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2 = 0, 0, 0, 0
    flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = None, None
    AMHOF, AMHOT, AMHOR = None, None, None
    street_to_num_mapper = {'first_run': -1, 'pre_flop_play': 0, 'on_flop': 1, 'on_turn': 2, 'on_river': 3}

    while True:
        # For each hand, we are inside this while loop
        action = None
        street_we_are_on = ftr.determine_on_what_street()
        latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])

        # one issue of detection is to know if we go into the below while statement and it is again our turn to act,
        # OR if it is people behind us yet to act and we are on the same street- need to make this distinction
        while streets_completed[street_we_are_on]:  # remain in this loop as long as we are on current street,
                                                    # but break if new street or previous street or we are on the next street.
            # We are on the next street
            street_we_are_on = ftr.determine_on_what_street()
            if street_to_num_mapper[street_we_are_on] > latest_street:
                print('moving on to next street')
                break
            # We are in a previous street than the latest one, so must be next hand -> FOLD
            if street_to_num_mapper[street_we_are_on] < latest_street:
                print('we are in previous stree than latest, i.e. new hand so FOLDING')
                logger.info('we are in previous stree than latest, i.e. new hand so FOLDING')
                break

            # We are on same street, and it is my turn to act again
            if is_it_my_turn_to_act.is_it_my_turn_to_act() and streets_completed[street_we_are_on] and street_we_are_on == ftr.determine_on_what_street():
                if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
                    break
                action, extra_information = analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                                                                           my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_to_num_mapper,
                                                                           AMHOF, AMHOT, AMHOR)
                if action == 'FOLD':
                    break

        # Check if we are in a previous street to the latest one seen.
        street_we_are_on = ftr.determine_on_what_street()
        if street_to_num_mapper[street_we_are_on] < latest_street:
            print('we are in a previous street to the latest one, i.e. new hand, so FOLDING')
            logger.info('we are in a previous street to the latest one, i.e. new hand, so FOLDING')
            break
        if action == 'FOLD':
            click_fold_call_bet('FOLD', False)
            break

        # Fill in strength of my hand on each street
        if not streets_completed[street_we_are_on]:
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
            hand_ratings_board1_summary, hand_ratings_board2_summary, \
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, \
            streets_completed, misdetected_board, \
            AMHOF, AMHOT, AMHOR = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)

            print(f'finished filling in my hand rating on street: {street_we_are_on}, waiting for my turn to act.')
            if misdetected_board:
                print('####################  BOARD WAS MISDETECTED, FOLDING CURRENT HAND  ###########################')
                print(f'We are on street {ftr.determine_on_what_street()}')
                click_fold_call_bet('FOLD', False)
                break

        street_we_are_on = ftr.determine_on_what_street()
        if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
            print('pre_flop edge case has been hit, so breaking out of hand ###############')
            break

        if action == 'FOLD':
            click_fold_call_bet('FOLD', False)
            break

    print('############end of hand detected, moving to new hand##############')
    logger.info('#########end of hand detected, moving to new hand#############')
    return


def generate_print_and_log_static_info():
    my_position = None
    num_list = None
    suit_list = None
    big_blind = None
    my_pos_in_current_hand = None
    static_info_detection_failed = False
    # generate static information
    try:
        my_position = rfot.take_ss_and_determine_position()
        num_suit_list_generator = rfot.run_num_list_suit_list(1)
        num_list = num_suit_list_generator[0]
        suit_list = num_suit_list_generator[1]
        big_blind = 0.2
        print(f'my_position:{my_position}')
        print(f'num_list:{num_list}')
        print(f'suit_list:{suit_list}')
        print(f'big_blind:{big_blind}')
        logger.info(f"my_position is: {my_position}")
        logger.info(f"num_list is: {num_list}")
        logger.info(f"suit_list is: {suit_list}")
        logger.info(f"big_blind is: {big_blind}")
        my_pos_in_current_hand = my_position
    except:
        print('##############ALERT##############')
        print('SOMETHING BROKE IN generate_print_log_static_info function while generating static info')
        print('FOLDING current hand and moving onto next one')
        static_info_detection_failed = True

    return my_position, num_list, suit_list, big_blind, my_pos_in_current_hand, static_info_detection_failed


# while True:
#     if check_if_my_cards_are_live():
#         print('#################### NOW STARTING A NEW HAND ###############')
#         my_position, num_list, suit_list, big_blind, my_pos_in_current_hand, static_info_detection_failed = generate_print_and_log_static_info()
#
#         # if any of static info misdetected, we move to next hand automatically
#         if static_info_detection_failed:
#             print('##############ALERT##############')
#             print('static info generation MISDETECTED, folding current hand')
#             breakpoint()
#             click_fold_call_bet('FOLD', False)  # Folding current hand to move to next hand
#         else:
#             if ftr.determine_on_what_street() in ('pre_flop_play', 'on_flop'):  # on_flop in case it is bomb pot
#                 # Below will keep the bot running even if an Exception is hit
#                 try:
#                     run_new_hand()  # ENTRY POINT!!!!
#                 except Exception as e:
#                     os.system("echo 'BEER TIME!'")
#                     os.system("say 'BEER TIME!'")
#                     logging.exception('Hit an Exception in code, see test2.txt for more details')
#                     print(f'Exception in code hit, it looks like: {e}')
#
#             else:
#                 print('Looks like we started running bot on turn or river, folding and moving to next hand')
#                 while ftr.determine_on_what_street() not in ('pre_flop_play', 'on_flop'):
#                     time.sleep(2)
#                     if is_it_my_turn_to_act.is_it_my_turn_to_act():
#                         click_fold_call_bet('FOLD', False)  # Folding current hand to move to next hand
#     else:
#         time.sleep(2)


# BELOW IS TO HELP TRACK TIMING OF FUNCTIONS
# start_time = time.time()
# end_time = time.time()
# print(f'RPF above and pre_flop_action takes {round(end_time-start_time)}, "seconds")')
