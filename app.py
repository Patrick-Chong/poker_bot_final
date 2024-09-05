from all_the_steps_with_coordinates.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
from all_the_steps_with_coordinates.step_4_flop_turn_river.flop_turn_river import FlopTurnRiver
from all_the_steps_with_coordinates.step_3_stack_sizes.my_stack import get_stack_sizes
from all_the_steps_with_coordinates.step_5_how_muchbet_and_in_pot.pot_size_and_action_behind import PotSizeAndActionBehindMe
from all_the_steps_with_coordinates.step_6_number_of_players_in_pot.num_of_players_in_pot import PlayersLeftInPot
from all_the_steps_with_coordinates.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop import RunPreFlop, ShouldWePlayThisPreFlopHand
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseMyHandOnFlop, AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseMyHandOnTurn, AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseMyHandOnRiver, AnalyseRiverDecision
from CLICKING import click_fold_call_bet
from exploit import possible_exploit_on_flop, possible_exploit_on_turn
from exploitable_board_check import exploitable_board
from get_static_info_pre_flop import RunFirstOneTime
from flop_turn_river_cards import TheFlop, TheTurn, TheRiver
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


def are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me, pot_size, my_SPR, stack_tracker, guy_to_right_bet_size):
    """
    Check raise conditions are met if players ahead of me and my_SPR is between 4 and 40, look in my notes for calculation.
    """
    if not no_players_to_act_ahead_of_me:
        return False
    if guy_to_right_bet_size:
        return False
    pos_of_players_ahead_of_me = []
    pos_of_players_ahead_of_me_not_folded = []
    if my_position != 6:
        pos_of_players_ahead_of_me = [pos for pos in range(my_position+1, 7)]
    for pos in pos_of_players_ahead_of_me:
        if not fold_tracker[pos]:
            pos_of_players_ahead_of_me_not_folded.append(pos)

    if 4 < my_SPR < 40:
        return True

    return False


def check_first_bettor_conditions(no_players_to_act_ahead_of_me, fold_tracker):
    """Returns True if first_bettor conditions are met, they are:
    - I am last or second last to act.
    - There is a max of 4 players in the pot"""
    if no_players_to_act_ahead_of_me > 1:
        return False
    no_players_in_pot = 0
    for opp in fold_tracker:
        if not fold_tracker[opp]:
            no_players_in_pot += 1
    if no_players_in_pot > 4:
        return False
    return True


def go_to_the_right_street(action, street_we_are_on, extra_information, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                           my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, flop_turn_river_cards_board_1,
                           flop_turn_river_cards_board_2, is_board_exploitable_on_flop, AMHOF, AMHOT, AMHOR):

    if street_we_are_on == 'pre_flop_play':
        print('Running analysis pre_flop to see what action to take')
        logger.info('Running analysis pre_flop to see what action to take')
        does_my_hand_meet_5k_strat = my_hand_rating_made_on_board1
        extra_pre_flop_hands_to_play = my_hand_rating_made_on_board2
        action, extra_information = run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)

    elif street_we_are_on == 'on_flop':
        print('Running analysis on_flop to see what action to take')
        logger.info('Running analysis on_flop to see what action to take')
        if not AMHOF:
            print('broke in app.py like 90 running turn analysis without filling in my flop hand ratings??? ')
            breakpoint()
        action, extra_information = run_this_on_the_flop_app_dot_py(extra_information, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                    flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, is_board_exploitable_on_flop,
                                                                    AMHOF)
    elif street_we_are_on == 'on_turn':
        print('Running analysis on_turn to see what action to take')
        logger.info('Running analysis on_turn to see what action to take')
        if not AMHOT:
            print('broke in app.py like 100 running turn analysis without filling in my turn hand ratings??? ')
            breakpoint()
        action, extra_information = run_this_on_the_turn_app_dot_py(extra_information, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                    flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, AMHOF, AMHOT)
    elif street_we_are_on == 'on_river':
        print('Running analysis on_river to see what action to take')
        logger.info('Running analysis on_river to see what action to take')
        # Note signature of run_this_on_the_river_app_dot_py is different to flop and turn, don't go change it.
        action, extra_information = run_this_on_the_river_app_dot_py(extra_information, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                                     AMHOF, AMHOT, AMHOR)
    print(f'my action on {street_we_are_on} is {action}')
    return action, extra_information


def run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
    RPF = RunPreFlop(my_position, num_list, suit_list, big_blind)
    action_pre_flop, extra_information = RPF.pre_flop_action(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)
    click_fold_call_bet(action_pre_flop)

    # Available for me to use in future streets:
    # extra_information['i_bet_pre_flop']
    # extra_information['opp_bet_pre_flop']
    # extra_information['limped_pre_flop']

    return action_pre_flop, extra_information


def run_this_on_the_flop_app_dot_py(extra_information, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                    flop1, flop2, is_board_exploitable, AMHOF):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size()
    total_pot_including_bets = PSABM.total_bet_amount_under_pot()
    guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
    print(f'guy to right bet size ON THE FLOP is: {guy_to_right_bet_size}')
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker, my_SPR = get_stack_sizes(my_position, fold_tracker, pot_size)
    print(f'stack_tracker looks like: {stack_tracker}')
    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)
    exploit_on_flop = possible_exploit_on_flop(fold_tracker, my_position, guy_to_right_bet_size, is_board_exploitable, AMHOF,
                                               flop1, flop2, num_list, suit_list, no_players_to_act_ahead_of_me, extra_information)
    first_bettor_conditions_met = check_first_bettor_conditions(no_players_to_act_ahead_of_me, fold_tracker)
    AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)

    action_on_flop, first_bettor, check_raise_hand_condition = AFD.analyse_action_on_flop(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me)
    print(f'My MADE hand rating on flop1 is:{my_hand_rating_made_on_board1} and on flop2 is:{my_hand_rating_made_on_board2}')
    print(f'My DRAW hand rating on flop1 is:{my_hand_rating_draw_on_board1} and on flop2 is:{my_hand_rating_draw_on_board2}')
    logger.info(f'My MADE hand rating on flop1 is:{my_hand_rating_made_on_board1} and on flop2 is:{my_hand_rating_made_on_board2}')
    logger.info(f'My DRAW hand rating on flop1 is:{my_hand_rating_draw_on_board1} and on flop2 is:{my_hand_rating_draw_on_board2}')

    # EXPLOIT
    if action_on_flop == 'CALL' and not guy_to_right_bet_size and exploit_on_flop:
        if pot_size <= 7:
            print('BETTING because exploit on flop says so')
            logger.info('BETTING because exploit on flop says so')
            action_on_flop = 'BET'
        else:
            print('Exploit says to BET but pot size too large so will not')
            logger.info('Exploit says to BET but pot size too large so will not')
            action_on_flop = 'CALL'
    # FIRST BETTOR
    if action_on_flop == 'CALL' and not guy_to_right_bet_size and first_bettor and first_bettor_conditions_met:
        if guy_to_right_bet_size <= 7:
            print('BETTING because first_bettor says so')
            logger.info('BETTING because first_bettor says so')
            action_on_flop = 'BET'
        else:
            print('First_bettor says to BET but the pot size too large so will not')
            logger.info('First_bettor says to bet but the pot size too large so will not')
            action_on_flop = 'CALL'

    # Add check raise check here
    check_raise_spr_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me, pot_size, my_SPR, stack_tracker, guy_to_right_bet_size)

    click_fold_call_bet(action_on_flop, check_raise_hand_condition, check_raise_spr_conditions)
    extra_information['my_on_flop_action'] = action_on_flop

    extra_information['i_bet_on_flop'] = True if action_on_flop == 'BET' else False
    extra_information['opp_bet_on_flop'] = True if (guy_to_right_bet_size and action_on_flop == 'CALL') else False
    extra_information['checked_on_flop'] = True if (not guy_to_right_bet_size and action_on_flop == 'CALL') else False
    return action_on_flop, extra_information


def run_this_on_the_turn_app_dot_py(extra_information, my_hand_rating_on_turn1, my_hand_rating_on_turn2,
                                    my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, turn1, turn2, AMHOF, AMHOT):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size()
    guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
    print(f'pot_size on_turn is: {pot_size}')
    print(f'guy_to_right_bet_size on_turn is: {guy_to_right_bet_size}')
    logger.info(f'pot_size on_turn is: {pot_size}')
    logger.info(f'guy_to_right_bet_size on_turn is: {guy_to_right_bet_size}')
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker, my_SPR = get_stack_sizes(my_position, fold_tracker, pot_size)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)
    exploit_on_turn = possible_exploit_on_turn(fold_tracker, my_position, guy_to_right_bet_size,
                                               extra_information, AMHOF, AMHOT, turn1, turn2,
                                               no_players_to_act_ahead_of_me, pot_size)

    ATD = AnalyseTurnDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)

    action_on_turn, first_bettor, check_raise_hand_condition = ATD.analyse_action_on_turn(my_hand_rating_on_turn1, my_hand_rating_on_turn2,
                                                              my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                              extra_information, AMHOF, AMHOT, turn1, turn2, my_SPR)
    if action_on_turn == 'CALL' and not guy_to_right_bet_size:
        if exploit_on_turn:
            print('BETTING because exploit_on_turn says so')
            logger.info('BETTING because exploit_on_turn says so')
            action_on_turn = 'BET'
        elif first_bettor and (extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop')):
            if pot_size <= 8:
                print('BETTING because first_bettor on turn says so')
                logger.info('BETTING because first_bettor on turn says so')
                action_on_turn = 'BET'

    # Add check raise check here
    check_raise_spr_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me, pot_size, my_SPR, stack_tracker, guy_to_right_bet_size)

    click_fold_call_bet(action_on_turn, check_raise_hand_condition, check_raise_spr_conditions, guy_to_right_bet_size)
    print(f'My hand rating on turn1 is:{my_hand_rating_on_turn1} and on turn2 is:{my_hand_rating_on_turn2}')
    logger.info(f'My hand rating on turn1 is:{my_hand_rating_on_turn1} and on turn2 is:{my_hand_rating_on_turn2}')

    extra_information['i_bet_on_turn'] = True if action_on_turn == 'BET' else False
    extra_information['opp_bet_on_turn'] = True if guy_to_right_bet_size else False
    extra_information['checked_on_turn'] = True if not guy_to_right_bet_size and action_on_turn == 'CALL' else False
    return action_on_turn, extra_information


def run_this_on_the_river_app_dot_py(extra_information, river1, river2, AMHOF, AMHOT, AMHOR):

    PSABM = PotSizeAndActionBehindMe(my_position)
    pot_size = PSABM.pot_size()
    guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
    print(f'pot_size on_river is: {pot_size}')
    print(f'guy_to_right_bet_size on_river is: {guy_to_right_bet_size}')
    # print(f'how_much_can_i_bet_or_raise_to on_river is: {how_much_can_i_bet_or_raise_to}')
    logger.info(f'pot_size on_river is: {pot_size}')
    logger.info(f'guy_to_right_bet_size on_river is: {guy_to_right_bet_size}')
    # logger.info(f'how_much_can_i_bet_or_raise_to on_river is: {how_much_can_i_bet_or_raise_to}')
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker, my_SPR = get_stack_sizes(my_position, fold_tracker, pot_size)
    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position)

    ARD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2)

    # exploiting inside the analyse function because my hand rating is computed in there
    action_on_river, first_bettor, exploit_on_river = ARD.analyse_my_hand_against_river(fold_tracker, my_position,
                                                                                        guy_to_right_bet_size, extra_information,
                                                                                        AMHOF, AMHOT, AMHOR,
                                                                                        no_players_to_act_ahead_of_me)
    if action_on_river == 'CALL' and not guy_to_right_bet_size:
        if exploit_on_river:
            print('BETTING because exploit_on_river says so')
            logger.info('BETTING because exploit_on_river says so')
            action_on_river = 'BET'
        elif first_bettor and extra_information.get('checked_on_turn'):
            print('BETTING because first_bettor on river says so')
            logger.info('BETTING because first_bettor on river says so')
            action_on_river = 'BET'

    # Add check raise check here
    check_raise_spr_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me, pot_size, my_SPR, stack_tracker, guy_to_right_bet_size)

    check_raise_hand_condition = False  # need to figure out what scenarios I want to check raise! For now set it to False.
    click_fold_call_bet(action_on_river, check_raise_hand_condition, check_raise_spr_conditions, guy_to_right_bet_size)
    extra_information['my_on_river_action'] = action_on_river
    return action_on_river, extra_information


def fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR):
    """
    Fill my hand rating before it is my turn to act - I only need to know what is on the flop, turn or river
    to fill this in.
    """
    my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, = 0, 0, 0, 0
    response_to_three_bet, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = None, None, None
    misdetected_board, is_board_exploitable_on_flop = False, False

    street_we_are_on = ftr.determine_on_what_street()
    streets_completed[street_we_are_on] = True
    print(f'Filling in my hand_rating strength on street {street_we_are_on}')
    logger.info(f'Filling in my hand_rating strength on street {street_we_are_on}')

    if street_we_are_on == 'pre_flop_play':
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
            AMHOF = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2 = AMHOF.my_hand_ratings_on_both_flops(extra_information)
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = flop1, flop2
            print(f'flop1 looks like: {flop_turn_river_cards_board_1} and flop2 looks like: {flop_turn_river_cards_board_2}')
            logger.info(f'flop1 looks like: {flop_turn_river_cards_board_1} and flop2 looks like: {flop_turn_river_cards_board_2}')

            is_board_exploitable_on_flop = exploitable_board('on_flop', AMHOF, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, extra_information)

    elif street_we_are_on == 'on_turn':
        TT = TheTurn()
        turn1, turn2, misdetected_board = TT.organise_turn()
        if not misdetected_board:
            AMHOT = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2 = AMHOT.my_hand_ratings_on_both_turns()  # holds the maximum hand_rating on turn1 and turn2
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = turn1, turn2
            print(f'turn1 looks like: {flop_turn_river_cards_board_1} and turn2 looks like: {flop_turn_river_cards_board_2}')
            logger.info(f'turn1 looks like: {flop_turn_river_cards_board_1} and turn2 looks like: {flop_turn_river_cards_board_2}')
            # Exploitable turn moved forward to run when it is my turn to act,same with river

    elif street_we_are_on == 'on_river':
        # N.B. for the river I just 'set up' what I have, I don't actually fill in strength of my hands.
        # I also generate what the two river cards are of course.
        # Keep in mind this is done before it is my turn to act in most cases.
        TR = TheRiver()
        river1, river2, misdetected_board = TR.organise_river()
        if not misdetected_board:
            print(f'river1 looks like: {river1} and river2 looks like: {river2}')
            logger.info(f'river1 looks like: {river1} and river2 looks like: {river2}')
            AMHOR = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = river1, river2

    return my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, streets_completed, misdetected_board, \
           is_board_exploitable_on_flop, AMHOF, AMHOT, AMHOR


def analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                           my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           street_to_num_mapper, is_board_exploitable_on_flop, AMHOF, AMHOT, AMHOR):
    """
    """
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
                                                               flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                               is_board_exploitable_on_flop,
                                                               AMHOF, AMHOT, AMHOR)
            # DO NOT remove sleep, otherwise it detects my turn twice when it's supposed to do it once because of speed of while loop
            time.sleep(2)
            if action == 'FOLD':
                click_fold_call_bet('FOLD')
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
    is_board_exploitable_on_flop = False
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
                                                                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_to_num_mapper,
                                                                           is_board_exploitable_on_flop,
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
            click_fold_call_bet('FOLD')
            break

        # Fill in strength of my hand on each street
        if not streets_completed[street_we_are_on]:
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, \
            streets_completed, misdetected_board, is_board_exploitable_on_flop, \
            AMHOF, AMHOT, AMHOR = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR)

            print(f'finished filling in my hand rating on street: {street_we_are_on}, waiting for my turn to act.')
            if misdetected_board:
                print('####################  BOARD WAS MISDETECTED, FOLDING CURRENT HAND  ###########################')
                print(f'We are on street {ftr.determine_on_what_street()}')
                click_fold_call_bet('FOLD')
                break

        street_we_are_on = ftr.determine_on_what_street()
        if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
            print('pre_flop edge case has been hit, so breaking out of hand ###############')
            break

        if action == 'FOLD':
            click_fold_call_bet('FOLD')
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
        num_suit_list_generator = rfot.run_num_list_suit_list(1)  # insert table number - can be 1 to 4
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
        # my_position_seen used to determine pre_flop edge case - see above for more details
        my_pos_in_current_hand = my_position
    except:
        print('##############ALERT##############')
        print('SOMETHING BROKE IN generate_print_log_static_info function while generating static info')
        print('FOLDING current hand and moving onto next one')
        static_info_detection_failed = True

    return my_position, num_list, suit_list, big_blind, my_pos_in_current_hand, static_info_detection_failed


while True:
    if check_if_my_cards_are_live():
        print('#################### NOW STARTING A NEW HAND ###############')
        my_position, num_list, suit_list, big_blind, my_pos_in_current_hand, static_info_detection_failed = generate_print_and_log_static_info()

        # if any of static info misdetected, we move to next hand automatically
        if static_info_detection_failed:
            print('##############ALERT##############')
            print('static info generation MISDETECTED, folding current hand')
            click_fold_call_bet('FOLD')  # Folding current hand to move to next hand
        else:
            if ftr.determine_on_what_street() in ('pre_flop_play', 'on_flop'):  # on_flop in case it is bomb pot
                # Below will keep the bot running even if an Exception is hit
                try:
                    run_new_hand()  # ENTRY POINT!!!!
                except Exception as e:
                    os.system("echo 'BEER TIME!'")
                    os.system("say 'BEER TIME!'")
                    logging.exception('Hit an Exception in code, see test2.txt for more details')
                    print(f'Exception in code hit, it looks like: {e}')

            else:
                print('Looks like we started running bot on turn or river, folding and moving to next hand')
                while ftr.determine_on_what_street() not in ('pre_flop_play', 'on_flop'):
                    time.sleep(2)
                    if is_it_my_turn_to_act.is_it_my_turn_to_act():
                        click_fold_call_bet('FOLD')  # Folding current hand to move to next hand
    else:
        time.sleep(2)


# BELOW IS TO HELP TRACK TIMING OF FUNCTIONS
# start_time = time.time()
# end_time = time.time()
# print(f'RPF above and pre_flop_action takes {round(end_time-start_time)}, "seconds")')
