from all_steps_with_coordinates_old_laptop.step_1_my_button.my_button import take_ss_and_determine_position
from all_steps_with_coordinates_old_laptop.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
from all_steps_with_coordinates_old_laptop.step_2_my_hand.generate_num_and_suit_list import generate_num_list_from_my_hand
from all_steps_with_coordinates_old_laptop.step_4_determine_street.flop_turn_river import determine_on_what_street
from all_steps_with_coordinates_old_laptop.step_3_stack_and_pot_sizes.my_stack import get_stack_sizes_and_pot_size_and_fold_tracker
from all_steps_with_coordinates_old_laptop.step_5_all_in_detection.all_in_detection import all_in_detection
from all_steps_with_coordinates_old_laptop.step_7_detect_whos_turn_to_act.whos_turn_to_act import is_it_my_turn_to_act
from all_steps_with_coordinates_old_laptop.step_8_flop_turn_river_cards.flop_turn_river_cards import TheFlop, TheTurn, TheRiver
from all_steps_with_coordinates_old_laptop.step_10_chips_detection.chips_detection import detect_chips_in_front_of_players
from all_steps_with_coordinates_old_laptop.step_11_CLICKING.CLICKING import click_fold_call_bet

from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision

import traceback
import sys, pytesseract, os, pyautogui
from PIL import Image



import time
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


def calculate_no_players_to_act(fold_tracker, my_position, chips_detection, guy_to_right_bet_size):
    """Calculates how many players to act ahead of my before action is closed.
    N.B. it is different if someone BETs vs. no one BETs.

    - If no bets, no_players_to_act_ahead_of_me is simply the number of players between
    me and button going clockwise.

    - If someone BET (not 3-bet just BET), then:
    To calculate no_players_to_act_ahead_of_me:
        Find first player who bet going ANTI-CLOCKWISE from my_position.
        Then no_players_to_act_ahead_of_me are the number of players between me and the guy going CLOCKWISE
        who have not folded and checked/not acted, i.e. their stacks are still the same from start of street to my_turn stack.

    TODO: (for now calculate everything as though it has not been 3-bet but only BET)
    - If someone 3-bet, then this needs further calculation.

    FOR GOOD VISUALISATION, SEE BOT_RUN22_1 RECENT 15:31; THIS IS FOR JUST A BET, BUT YOU CAN IMAGINE 3-BET.

    N.B. ADDED LATER:
    - If someone min_bets or bets less than 30% pot, set their chips_detection here to 0, so no_players_to_act_ahead_of_me
    is calculated correctly.
    """
    # if someone min_bets or bets less than 30% pot, set chips_detection to 0
    if not guy_to_right_bet_size:
        temp_chips_detection = {chips_detection[pos]: False for pos in chips_detection}
    else:
        temp_chips_detection = chips_detection

    no_of_players_to_act_ahead_of_me = 0
    # If no one BET
    if not any(temp_chips_detection[opp] for opp in temp_chips_detection):
        if my_position == 6:
            return 0
        # Gather positions between me and button
        positions_between_me_and_button = [i for i in range(my_position+1, 7)]
        # Check if those positions have folded
        for position in positions_between_me_and_button:
            if not fold_tracker[position]:
                no_of_players_to_act_ahead_of_me += 1
        return no_of_players_to_act_ahead_of_me

    # If someone bet - see function comments on the calculation
    else:
        potential_orange = my_position -1
        if potential_orange == 0:
            potential_orange = 6
        while not temp_chips_detection.get(potential_orange):
            potential_orange -= 1
            if potential_orange == 0:
                potential_orange = 6

        # potential_orange points to the position of player directly behind me who has BET
        # To calculate no_players_to_act_ahead_of_me, find no. players between me and potential_orange who have checked (i.e. stacks not changed)
        pos = my_position + 1
        if pos == 7:
            pos = 1
        while pos != potential_orange:
            if not fold_tracker[pos] and not temp_chips_detection[pos]:
                no_of_players_to_act_ahead_of_me += 1
            pos += 1
            if pos == 7:
                pos = 1

    return no_of_players_to_act_ahead_of_me


def short_stack_all_in_bet_gen(SPR_of_table_not_including_me, pot_size, biggest_bet, my_SPR_before_any_betting,
                               chips_detection, street_we_are_on):
    """Inspiration: old_bot_run6_2 scenario2
    Opp bet 3.74 into pot of 12 and my stack is 25.35 and someone else has 60 in stack.

    So say if opp bets < 50% pot and my SPR is >= 1.5. and opp is all in with that bet, then return True
    """
    if street_we_are_on == 'on_turn':
        if biggest_bet <= 0.5 * pot_size and my_SPR_before_any_betting >= 1.5 * pot_size:
            pos_of_bettors = [pos for pos in chips_detection if chips_detection[pos]]
            # if any of bettor's stack is 0 -> they are all in
            if any(not SPR_of_table_not_including_me[pos] for pos in pos_of_bettors):
                return True
    return False


def am_i_in_position_to_bettor_calculator(chips_detection, guy_to_right_bet_size, my_position=None):
    """
    To calculate this, I need to check between me and the button, going backwards
    if anyone bet, if there is then I am IP to the person betting
    otherwise I am OOP.

    HOWEVER if there are two oranges, it could be that someone behind me bet, I called,
    then someone ahead of me raised!
    But when it comes back to me the above still holds true! it will still be the
    first guy to my left who bet that I need to be concerned with to determine
    if I am in position to them.

    N.B. TO BE CLEAR, this calculates if I am in position of the bettor on the CURRENT STREET.
    Because it is often useful to know if I am in position of bettor of previous street, but I
    capture that in extra_information().

    N.B. ALSO, if no one has bet, then return False! - the way I use the variable returned by
    this function is to check if I am in position, then I am betting. So if no one has bet,
    return False.
    """
    if any(chips_detection[opp] for opp in chips_detection):
        potential_orange = my_position -1
        if potential_orange == 0:
            potential_orange = 6
        while not chips_detection.get(potential_orange):
            potential_orange -= 1
            if potential_orange == 0:
                potential_orange = 6
        # potential_orange points to the position of first orange going anti-clockwise
        if potential_orange > my_position:
            return False, potential_orange
        else:
            return True, potential_orange
    else:
        print(f'chips_detection looks like: {chips_detection}')
        logging.info(f'chips_detection looks like: {chips_detection}')
        os.system(
            f"echo 'Someone bet, but inside am I in position calculator no bets in chips_detection'")
        os.system(
            "say 'Someone bet, but inside am I in position calculator no bets in chips_detection'")
    return False, None


def my_SPR_calculator(stack_tracker_start_of_street, pot_size,biggest_bet,
                      my_position=None):
    """
    N.B. The only SPR of opp we care about is their stack_size / pot_size.
    Even if it is BET or 3-BET.
    We can calculate everything else around this in other places, and I do.

    N.B. If you are worried about not catching the situation where if you say bet 1SPR and opp raises to 1.5SPR and
    they are all in, look at the function check_real_raise().
    I do check if it is a 'legit' raise, if not I call it, and consider it as a call rather than raise.

    Added later, NOTE: if someone is all-in their stack is 0, so if you do any calculation with it -> SPR=0.
    So adjusting this if someone is all in, so that it doesn't end up as SPR=0.
    """

    # helper when someone bets/3-bts
    SPR_of_table_not_including_me = dict()
    # REMINDER: DO NOT INCLUDE MY SPR!!! V IMPORTANT
    # because I use this to calculate higest_SPR_of_other_players_in_pot, and this should NOT include me!

    # THE ONLY FIGURE I care about in terms of their SPR is their stack/pot_size.
    # N.B. round(10,2) -> 10    round(10.93284023, 2) -> 10.93
    for opp in stack_tracker_start_of_street:
        if opp != my_position:
            SPR_of_table_not_including_me[opp] = round(stack_tracker_start_of_street[opp] / pot_size, 2)

    return round((stack_tracker_start_of_street[my_position] / pot_size), 2), SPR_of_table_not_including_me


def are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                   pot_size, my_SPR_before_any_betting, guy_to_right_bet_size,
                                   street_we_are_on, check_raise_hand_condition, SPR_of_table_not_including_me,
                                   big_blind, no_players_in_pot):
    """
    Calculations below on when to check-raise ON THE TURN;
    (To guide this calculation, ON TURN I want to check-raise such that if opponent calls,
     on the next street they have <= 1 SPR on the river).
     TODO: not sure if the above is the only case, I thought in some cases I want to check raise
     TODO: to get most of it in so I DON'T need to face a BET, leaving SPR of 1 on the next street
     TODO: does the opposite of this.

     And I should bet out if on the river <= SPR.

     Calculations ON TURN:
     - If SPR is 4 then a bet on the turn would leave SPR 1 on the river.
     - If SPR is 13 then a check raise would leave SPR of 1 on the river.

     ############################################
     Calculations below on when to check-raise ON THE FLOP;
     - You want to check raise if you can get it into situation such that a full pot size bet on turn and river
     would either get the money all in, or anything more than that.
     (Keep in mind you are OOP, and I've chosen hands to CR where nuts are unlikely to change or I am dominating other hands)

     If pot is 1 He bets I CR to 4, there is 9 in the middle on the turn
     If I pot 9 there is 27 on the river.
     So he would have had to start out with 27 + 9 + 4 = 40; such that if I CR on flop and pot turn and river, money goes in.

     I supposed the question left to answer is how small would a stack be such that you would just lead out?
     Well, again I would want all the money to go in by river.
     If bet 1 on flop, he calls, there is 3 in the middle.
     I bet 3 on turn, he calls, there is 9 in the middle.
     On the river there is 9 to bet, so total would be: 9 + 3 + 1 = 13

     But if I was to give a bit of leeway, I would say I would want to bet out if SPR is 15ish on the flop.
     And I would want to check raise if SPR is 40ish or more on the flop.

     How about SPR 15 to 40? it won't be perfect;
     *****
     so let's say SPR 20 or LESS -> BET
     say SPR more than 20 -> CHECK RAISE
     *****

    Added LATER: Consideration of pot_size vs. big_blind
    The reason for this is that often only one person has a big stack, and the rest have smaller stacks or medium ones.
    So it's worth considering the pot_size vs. big_blind when deciding whether to check raise, since my current consideration is just
    looking at my_SPR_Before_betting and the highest_SPR of the opponents.

    A scenario that came up during bomb pot, which is what I play 99% of the time when running bot, is
    pot_size was 4.8 on the flop, and big_blind was 0.4.
    So that's 12 big_blinds.
    So I will say that if pot_size >= 12 * big_blind, then DO NOT check-raise and BET instead.
    """
    higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

    if not check_raise_hand_condition:
        # means we prefer to bet rather than check raise
        print('False for check_raise in analysis, so not check raising')
        return False
    if not no_players_to_act_ahead_of_me:
        # I am last so check raising not possible
        print('no one to act ahead of me, so not check raising')
        return False
    if guy_to_right_bet_size:
        # if someone behind me bets, I am just three-betting if I have strong hand
        # so check raise does not apply here. Just 'BET' will raise it.
        print('someone BET, so not check raising')
        return False
    # if no_players_in_pot >= 2 and no_players_to_act_ahead_of_me <= 1:
    #     # see bot_run42_flop_scenario_10
    #     print('only one person to act ahead of me and we are heads up, so not check raising???- need more than this to decide')
    #     return False
    if (pot_size >= big_blind * 10.5) and street_we_are_on=='on_flop':
        # See dr1 at time 4:58
        # 0.6 BB and pot is 6.3 ; I would bet in real life.
        # TODO: if I find any smaller, add it here and change the condition
        print('not check raising bcause pot is big enough I want to win it or build a pot by betting')
        return False
    if my_SPR_before_any_betting <= 1.99 or higest_SPR_of_other_players_in_pot <= 1.99:
        print('not check raising bcause my spr or highest SPR of players in pot too low, so just betting')
        return False

    # TODO: consider removing the below, once I have the figure for turn and river where I want to BET rather than check raise
    # ON TURN it is definitely less than 13.5 (was 13.5 changed to 4.5);
    # something like if I BET and there is 1.5 SPR on the river, then I should BET out on turn, so 4.5?
    if street_we_are_on == 'on_flop' and (my_SPR_before_any_betting >= 7 and higest_SPR_of_other_players_in_pot >= 7):
        # See test_recent_plays rr1_flop scenario1
        # If you bet with SPR of 6 and there is just one caller, SPR on turn will be around 1.67777; enough for a BET for any decent hand.
        logging.info('##### CHECK RAISE CONDITIONS ARE MET ON FLOP######')
        return True

    if street_we_are_on == 'on_turn' and my_SPR_before_any_betting > 3.5 and higest_SPR_of_other_players_in_pot > 3.5:
        logging.info('##### CHECK RAISE CONDITIONS ARE MET ON TURN######')
        return True

    # I've made up 4 but can change it. I think it makes sense
    if street_we_are_on == 'on_river' and (my_SPR_before_any_betting >= 4 and higest_SPR_of_other_players_in_pot >= 4):
        print('##### CHECK RAISE CONDITIONS ARE MET ON RIVER######')
        logging.info('##### CHECK RAISE CONDITIONS ARE MET ON RIVER######')
        return True

    return False


def bet_check(pot_size, total_pot_incl_bets):
    """Inspiration- new_bot_run30_scenario13; where chips detection did not detect chips in front of someone"""
    # if total_pot_incl_bets - pot_size >= 0:
        # os.system("echo no bets detected in chips detection but total pot size is greater than pot size, PLEASE LOOK'")
        # os.system("say 'no bets detected in chips detection but total pot size is greater than pot size, PLEASE LOOK'")


def check_real_bet(biggest_bet, pot_size, stack_tracker_start_of_street,
                   hand_ratings_board1_summary, hand_ratings_board2_summary, my_position,
                   street_we_are_on, total_pot_incl_bets=None,
                   AMHOF=None, AMHOT=None, AMHOR=None):
    """This function will check if someone bet < 30% pot, as I will treat this as a check.
       It will account for the fact that if others called behind the bet.

    ######
    Small but very important bug found: old_bot_run5_turn scenario2
    Where there is a min-bet followed by callers and guy last to act or somewhere
    towards the end bets the full-size of the POT.
    """
    if stack_tracker_start_of_street.get(my_position) <= 0.20 * pot_size:
        print(f'My stack is less than 20% of the pot, never FOLDING.')
        logging.info(f'My stack is less than 20% of the pot, never FOLDING.')
        # *****BY treating it as a Fake bet it will call if someone bets
        return False
    if total_pot_incl_bets:
        total_bets_so_far = total_pot_incl_bets - pot_size
        if total_bets_so_far < 0.3 * pot_size:
            print('Fake bet detected, total_bets is less than a third of pot_size')
            logging.info('Fake bet detected, total_bets is less than a third of pot_size')
            return False

    # If anyone BET, check if it is 'real'
    if biggest_bet:
        if biggest_bet > 0.3 * pot_size:
            print(f'Real bet detected on {street_we_are_on}')
            logging.info(f'Real bet detected on {street_we_are_on}')
            return True
        else:
            # Bet is less than 30% of the pot, if BOTH flops are completed then check if I have anything rated, otherwise no point continuing
            if street_we_are_on == 'on_flop' and (
                    not AMHOF.nothing_completed_flop1 and not AMHOF.nothing_completed_flop2):
                if not any(hand_ratings_board1_summary[rated] for rated in hand_ratings_board1_summary) and not any(
                        hand_ratings_board2_summary[rated] for rated in hand_ratings_board2_summary):
                    print('# Fake bet detected, but I have nothing rated and both flops completed, FOLDING')
                    logging.info('# Fake bet detected, but I have nothing rated and both flops completed, FOLDING')
                    return True
            elif street_we_are_on == 'on_turn' and (
                    not AMHOT.nothing_completed_turn1 and not AMHOT.nothing_completed_turn2):
                if not any(hand_ratings_board1_summary[rated] for rated in hand_ratings_board1_summary) and not any(
                        hand_ratings_board2_summary[rated] for rated in hand_ratings_board2_summary):
                    print('# Fake bet detected, but I have nothing rated and both turns completed, FOLDING')
                    logging.info('# Fake bet detected, but I have nothing rated and both turns completed, FOLDING')
                    return True
            elif street_we_are_on == 'on_river' and (
                    not AMHOR.nothing_completed_river1 and not AMHOR.nothing_completed_river2):
                if not any(hand_ratings_board1_summary[rated] for rated in hand_ratings_board1_summary) and not any(
                        hand_ratings_board2_summary[rated] for rated in hand_ratings_board2_summary):
                    print('# Fake bet detected, but I have nothing rated and both river completed, FOLDING')
                    logging.info('# Fake bet detected, but I have nothing rated and both river completed, FOLDING')
                    return True

            print('Fake bet detected and either I have something rated or nothing completed on at least one flop, so continue')
            logging.info('Fake bet detected and either I have something rated or nothing completed on at least one flop, so continue')
            return False
    return False


def go_to_the_right_street(my_position, num_list, suit_list, action, street_we_are_on, extra_information,
                           my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           AMHOF, AMHOT, AMHOR, stack_tracker_start_of_street, streets_completed):
    all_in_detected = False

    if street_we_are_on == 'on_flop':
        print('Running analysis on_flop to see what action to take')
        action, extra_information, stack_tracker_my_turn, all_in_detected = run_this_on_the_flop_app_dot_py(
                                                                            my_position, num_list, suit_list, extra_information, AMHOF,
                                                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                            street_we_are_on, stack_tracker_start_of_street, streets_completed)
    elif street_we_are_on == 'on_turn':
        print('Running analysis on_turn to see what action to take')
        if not AMHOT:
            print('broke in app.py like 100 running turn analysis without filling in my turn hand ratings??? ')
        action, extra_information, stack_tracker_my_turn, all_in_detected = run_this_on_the_turn_app_dot_py(my_position, num_list, suit_list,
                                                                            extra_information, AMHOF, AMHOT,
                                                                            hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                            street_we_are_on, stack_tracker_start_of_street,
                                                                            streets_completed)
    elif street_we_are_on == 'on_river':
        print('Running analysis on_river to see what action to take')
        # Note signature of run_this_on_the_river_app_dot_py is different from flop and turn, do NOT change it.
        action, extra_information, stack_tracker_my_turn, all_in_detected = run_this_on_the_river_app_dot_py(
                                                                    my_position, num_list, suit_list, extra_information, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                                     AMHOF, AMHOT, AMHOR, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                     hand_ratings_board1_summary, hand_ratings_board2_summary, street_we_are_on,
                                                                     stack_tracker_start_of_street, streets_completed)
    return action, extra_information, stack_tracker_my_turn, all_in_detected


def check_real_raise(biggest_bet, pot_size, has_it_been_three_bet):
    """This function will cover the edge case where
    if I bet 1 SPR on the flop, and someone has 1.8 SPR for example,
    my bot will treat it as a real guy_to_right_bet_size, and my
    action may be influenced/changed by this, i.e. I could be folding
    when I definitely should not be.
    OR
    If someone bets 1SPR, and I call, and someone raises to 1.8 SPR
    or something just more than 1 SPR, I may fold when I shouldn't and wouldn't in real life.

    This function is to calculate and capture those moments, and to make sure that I CALL
    those scenarios, where it is a 'fake bet' so to speak.

    *****
    I would say anything less than a 2 SPR raise I won't consider a raise and would call.
    i.e. any raise that is NOT AT LEAST DOUBLE what is BET
    *****

    e.g. pot is 7.2, I bet 7.2, opp raises all in with 10;
    bet_amount is calculated to be 10, which is <= 2*pot_size


    TODO: Below issue is partly resolved, but I don't believe it is fully, it is the best I can do for now
    Bot_run issues:
    on river, first to act bets 1.2 into pot of 9, I call because it is a fake bet.
    It is three-way pot and last to act raises to 14.
    Because of the calculation below it thinks it is a 'min raise', and so calls it off.
    (bot_run47 1:24:56)

    SOLUTION: Only call it off if guy_to_right_bet_size or if my_plaque is orange!
    This doesn't actually work because the second time round it comes to me, guy_to_right_bet_size will
    detect a real BET.
    There is no easy nice solution.

    But can improve it by saying that if two oranges or more detected, then expect the bet_amount
    to be larger, otherwise treat it as a REAL raise.
    """
    if has_it_been_three_bet:
        return True

    # EDGE CASE! - if it is back to me to act and I was one of the callers;
    # remove me as a caller to calculate real/correct bet_amount - this is defo correct, don't change it.
    if biggest_bet:
        # See bottom of function comment; expect if two bettors
        if biggest_bet <= 1.8 * pot_size:
            return False
        else:
            print(f'I called or bet, and a small raise was detected so I am treating it as a call'
                  f'and calling it myself, bet_amount calculated is {biggest_bet}')
            logging.info(f'I called or bet, and a small raise was detected so I am treating it as a call'
                        f'and calling it myself, bet_amount calculated is {biggest_bet}')
            return True

    if biggest_bet <= 1.8 * pot_size:
        print(f'I called or bet, and a small raise was detected so I am treating it as a call'
              f'and calling it myself, bet_amount calculated is {biggest_bet}')
        logging.info(f'I called or bet, and a small raise was detected so I am treating it as a call'
                    f'and calling it myself, bet_amount calculated is {biggest_bet}')
        return False

    return True


def fix_stack_more_than_thousand(v):
    """If a stack is more than 1000, something is not right - don't think I've seen this ever, or extremely rarely on 3/6 tables
    stack_trackers are floats, so need conversion to string to play around with the decimals"""
    # Convert float to string
    if isinstance(v, float):
        v = str(v)
    # Fix values over 1000
    try:
        if float(v) > 1000:
            v = v.replace('.', '')
            v = v[:2] + '.' + v[2:]
        v = float(v)
    except Exception:
        pass
    return v


def validate_stack_trackers(stack_tracker_start_of_street, stack_tracker_my_turn, my_position,
                            fold_tracker, chips_detection, pot_size, second_attempt=False, total_pot_incl_bets=0):
    """
    See dr17_scenario2 on turn.

    My stack was detected on flop everywhere correctly as 176.6, then on turn
    FIRST TIME ON STREET detected as 1.7, but my turn detected as 176.6.

    Disaster if it thinks my stack is tiny, I want to avoid this, so if my stack is 99x smaller or larger
    when comparing them from start of street and end of street.
    Same disaster if it detects opp's stack as tiny when it is in fact huge, as I will push to go all in!

    If you think about it - doesn't matter if someone BETs or 5 bets, my stack generally should NEVER be 100* smaller
    between my turn and start of street.
    """
    if not stack_tracker_my_turn:  # it is empty when no one bets, so nothing to validate
        return stack_tracker_start_of_street, stack_tracker_my_turn
    print(f'stack_tracker_start_of_street is: {stack_tracker_start_of_street}')
    logging.info(f'stack_tracker_start_of_street is: {stack_tracker_start_of_street}')
    print(f'stack_tracker_my_turn is: {stack_tracker_my_turn}')
    logging.info(f'stack_tracker_my_turn is: {stack_tracker_my_turn}')

    # new_bot_run41_scenario3; if we have 4 digits no matter what table, you know that is the stack that is too big,
    # So let's adjust it here first before going into the below
    stack_tracker_start_of_street = {k: fix_stack_more_than_thousand(v) for k, v in stack_tracker_start_of_street.items()}
    stack_tracker_my_turn = {k: fix_stack_more_than_thousand(v) for k, v in stack_tracker_my_turn.items()}

    # REMINDER: see bot_run8_scenario1 on flop, it went the wrong way by multiplying by 100 when it should have divided by 100.
    # SO we should compare the stack to other stacks to decide whether to multiply the smaller one by 100 or,
    # dividing the larger one by 100.
    for pos in stack_tracker_start_of_street:
        if stack_tracker_start_of_street[pos] != 0 and stack_tracker_my_turn[pos] != 0:
            # Adjust stack_tracker_start_of_street
            if stack_tracker_start_of_street[pos] > 99 * stack_tracker_my_turn[pos]:
                for pos in stack_tracker_start_of_street:
                    if stack_tracker_start_of_street[pos] > 99 * stack_tracker_my_turn[pos]:
                        if any([stack_tracker_start_of_street[pos] > stack * 50 for position, stack in
                                enumerate(stack_tracker_start_of_street) if stack != 0 and position != pos]):
                            stack_tracker_my_turn[pos] = stack_tracker_my_turn[pos] * 100
                            # CHANGING THE BELOW, SEE THE LAST COMMENT ABOVE; ALWAYS MULTIPLY UP, as it never detects TOO SMALL, only TOO BIG.
                            # print(f'DIVIDING stack_start_of_street of pos {pos} by 100 as it is 100X bigger than my_turn_stack of pos {pos}')
                            # logging.info(f'DIVIDING stack_start_of_street of pos {pos} by 100 as it is 100X bigger than my_turn_stack of pos {pos}')
                            print(
                                f'MULTIPLYING stack_tracker_my_turn of pos {pos} by 100 as it is 100X smaller than my_turn_stack of pos {pos}')
                            logging.info(
                                f'MULTIPLYING stack_tracker_my_turn of pos {pos} by 100 as it is 100X smaller than my_turn_stack of pos {pos}')

                    if stack_tracker_start_of_street[pos] * 99 < stack_tracker_my_turn[pos]:
                        if any([stack_tracker_start_of_street[pos] < (stack_tracker_start_of_street[position] / 50)
                                for position, stack in enumerate(stack_tracker_start_of_street, 1) if
                                stack != 0 and position != pos]):
                            stack_tracker_start_of_street[pos] = stack_tracker_start_of_street[pos] * 100
                            print(f'MULTIPLYING stack_start_of_street of pos {pos} by 100 as it is 100X smaller than my_turn_stack of pos {pos}')
                            logging.info(f'MULTIPLYING stack_start_of_street of pos {pos} by 100 as it is 100X smaller than my_turn_stack of pos {pos}')

            #### Adjust stack_tracker_my_turn ######
            # TODO: IMPORTANT: encountered this issue in new_bot_run37 scenario16 where guy's stack detected as 1.65 on start of street then 157 on my turn
            #   or something around those numbers, so the bet detected was TINY, when in fact the start of street stack was 165! So a bet of 8 was made!
            if stack_tracker_my_turn[pos] > 99 * stack_tracker_start_of_street[pos]:
                # TO CHECK, I will see if he has bet, and if the bet is <= total_pot_incl_bets - pot_size
                # if so, then I will multiply up his start of street stack by 100
                # Otherwise it doesn't really matter, except for SPR, but the issue I encountered as described above was when he bet
                if chips_detection.get(pos):
                    if stack_tracker_start_of_street[pos] - (
                            100 * stack_tracker_my_turn[pos]) <= total_pot_incl_bets - pot_size:
                        stack_tracker_start_of_street[pos] = stack_tracker_start_of_street[pos] * 100
                        print(
                            f'MULTIPLYING stack_start_of_street of pos {pos} as it is deemed to be 100 smaller than supposed to be based on my calculation')
                        logging.info(
                            f'MULTIPLYING stack_start_of_street of pos {pos} as it is deemed to be 100 smaller than supposed to be based on my calculation')


    # VALIDATE THAT BOTH STACK TRACKERS ARE OF LENGTH 6
    if len(stack_tracker_start_of_street) != 6 or len(stack_tracker_my_turn) != 6:
        print(f'Length of stack_tracker_start_of_street is not 6, it looks like: {stack_tracker_start_of_street}, '
              f'length of stack_tracker_my_turn is not 6, it looks like: {stack_tracker_my_turn}')
        logging.info(f'Length of stack_tracker_start_of_street is not 6, it looks like: {stack_tracker_start_of_street}, '
                    f'length of stack_tracker_my_turn is not 6, it looks like: {stack_tracker_my_turn}')
        breakpoint()

    # bot_run24_recent 24:20
    # if someone has gone all in, but total_pot_incl_bets is not at least more than their all-in, something is not right
    # TODO: I couldn't figure out why the stack was being set to 0, even though they have not folded, which is why I am adding this for now
    # This comes up quite often, I think the patch for now is to set their my_turn stack to what it is start of street.
    if total_pot_incl_bets:
        for pos in fold_tracker:
            if not fold_tracker[pos] and stack_tracker_my_turn[pos] == 0 and stack_tracker_start_of_street[
                pos] != 0:
                if total_pot_incl_bets < (stack_tracker_my_turn[pos] - stack_tracker_start_of_street[pos]):
                    stack_tracker_my_turn[pos] = stack_tracker_start_of_street[pos]
                    os.system(
                        f"echo 'Player in position {pos} has gone all in, but total_pot_incl_bets is not at least more than their all-in, setting"
                        f"their my turn stack to start of street stack.'")
                    os.system(
                        f"say 'Player in position {pos} has gone all in, but total_pot_incl_bets is not at least more than their all-in, setting"
                        f"their my turn stack to start of street stack.'")

            # One of the latest bot_runs; start stack is 0, they have not folded then my turn stack is non-0,
            # set start stack to my turn stack, and make noise to alert of this
            if not fold_tracker[pos] and stack_tracker_start_of_street[pos] == 0 and stack_tracker_my_turn[pos] != 0:
                stack_tracker_start_of_street[pos] = stack_tracker_my_turn[pos]
                os.system(
                    f"echo 'Player in position {pos} has not folded, but their start of street stack is 0 and their my turn stack is non zero, "
                    f"setting their start stack to my turn stack.'")
                os.system(
                    f"echo 'Player in position {pos} has not folded, but their start of street stack is 0 and their my turn stack is non zero, "
                    f"setting their start stack to my turn stack.'")

    # bot_run7_flop_scenario7 stack_tracker_start_of_street set wrong pos's stack to 0
    # but stack_tracker_my_turn set the right one to 0
    # VALIDATE that from start to my turn, the stack CANNOT GO UP IN VALUE!
    # Otherwise, something has been misdetected.

    # bot_run21_2_flop_scenario1;
    # stack_tracker_start_of_street = {3: 91.1, 4: 272.4, 5: 9.7, 6: 37.7, 1: 38.4, 2: 16.8}
    # stack_tracker_my_turn_on_flop = {3: 91.1, 4: 23.2, 5: 0, 6: 19.7, 1: 0, 2: 0}
    # is this possible? NO. It is pot limit omaha, how can guy in pos 4 bet over 200?
    # Solution for now is to retry getting my_turn stack sizes; and re-run this validation one time.

    #N.B. there was a bunch of code that corrected the above scenario (position 4).
    # But in my mind worst case it means position 4 just has a massive SPR, which is never a bad thing
    # however! - if it is detected as something tiny, then it is an issue.
    # Something to monitor


    return stack_tracker_start_of_street, stack_tracker_my_turn


def biggest_bet_calculation(total_pot_incl_bets, pot_size, chips_detection,
                            stack_tracker_start_of_street, stack_tracker_my_turn,
                            fold_tracker):
    """Returns the biggest_bet and has_it_been_three_bet.

    ****NOTE**** FOUND A BUG - old_bot_run5_scenario4
    There was an issue with calculating three-bets using:
    total_bet_if_everyone_pot_bets = pot_size * no_players_who_bet_or_call
    excess_bet_over_pot_size_bet = total_pot_incl_bets - total_bet_if_everyone_pot_bets

    Because, and this happened in old_bot_run5_scenario4; someone min-bet from first position (0.4)
    into a pot of 9, then three people including myself called, then last to act bets POT (11.40).
    If we use the above calculation to calculate whether it has been 3-bet, then
    total_bet_if_everyone_pot_bets = 9 * 4 = 36
    excess_bet_over_pot_size_bet = 22 - 36 = -14

    ~~~~~~~~~~~~~~~~~~~~~~~~~
    Actually we don't even get to the second part of the function which is what I have above,
    because the first few lines of the function was:

    total_bet = total_pot_incl_bets - pot_size = 22 - 9 = 13
    no_players_who_bet_or_call = sum(bet for bet in chips_detection.values() if bet) = 5
    each_plyr_potential_bet = total_bet / no_players_who_bet_or_call = 2.6

    And it returns False to whether it has been three-bet.


    ######################
    THE SOLUTION (more as a fail-safe than solution);
    Start by iterating over each stack in stack_tracker doesn't matter which one,
    And calculate stack_tracker_start_of_street[pos] - stack_tracker_my_turn[pos];
    (NOTE IT WILL BE MISDETECTED AT TIME)
    And if this value is > 2 * pot_size, then we can say it has been a three-bet.

    AND, you can set the biggest_bet as the largest of the above stack_tracker difference.
    ######################
    N.B. This relies on stack_tracker detecting things accurately; not also I changed
    stack_tracker_my_turn to be the same as stack_tracker_start_of_street, which when I look
    at the logs captures things 100% correctly from the ones I've checked.

    TODO: stacks still get misdetected; not that much but they do.
        - e.g. new_bot_run29_scenario7; start of stack is 19.1 then on my turn after calling a bet of 2.1 stack detected as 117 rather than 17.
        - e.g. new_bot_run30_scenario6; start of stack is 2.0 (it is actually 20 in stack) then on my turn after he bet 11.32
    """
    # N.B. We only enter this function is someone has bet.
    biggest_bet = 0
    for pos in stack_tracker_start_of_street:
        if chips_detection[pos] and not fold_tracker[pos]:
            if stack_tracker_start_of_street[pos]:
                try:
                    biggest_bet = max(stack_tracker_start_of_street[pos] - stack_tracker_my_turn[pos], biggest_bet)
                except:
                    print(f'error calculating diff in stacks start of street and my turn for pos {pos} in biggest_bet_calculation')
                    logging.info(f'error calculating diff in stacks start of street and my turn for pos {pos} in biggest_bet_calculation')

    if biggest_bet < 0:
        print(f'biggest_bet calculated is negative, setting it to pot_size')
        logging.info(f'biggest_bet calculated is negative, setting it to pot_size')
        biggest_bet = pot_size

    if biggest_bet > 2.5 * pot_size:
        logging.info(f'##### THREE BET DETECTED,HERE ARE THE DETAILS########')
        logging.info(f'biggest_bet calculated via stack_tracker difference = {biggest_bet}')
        logging.info(f'total_pot_incl_bets = {total_pot_incl_bets}')
        logging.info(f'pot_size = {pot_size}')
        logging.info('####################################################')
        return biggest_bet, True
    else:
        return biggest_bet, False



def pot_size_adjustment(pot_size, big_blind, total_pot_incl_bets):
    pot_size = pot_size * 100 if (pot_size < 1 and big_blind > 0.1) else pot_size
    if pot_size >= 1000 * big_blind:
        pot_size = pot_size / 100
    if pot_size == 210:
        pot_size = 2.10
    if total_pot_incl_bets:
        pot_size = pot_size * 100 if total_pot_incl_bets == pot_size * 100 else pot_size
    if total_pot_incl_bets:
        pot_size = pot_size * 100 if total_pot_incl_bets == pot_size * 100 else pot_size
        if pot_size > total_pot_incl_bets:
            print('pot size is greater than total pot size, dividing pot size by 100')
            logging.info('pot size is greater than total pot size, dividing pot size by 100')
            logging.info(f'pot size looks like: {pot_size} //// total_pot_incl_bets looks like: {total_pot_incl_bets}')
            pot_size = pot_size / 100

    # only for old laptop
    pot_size = 2.1 if pot_size == 210 else pot_size
    return pot_size


def no_players_in_pot_calc(fold_tracker, chips_detection, stack_tracker_my_turn):
    """
    BELOW CALCULATION IS BASED ON THE FOLLOWING IMPORTANT POINT:
    One adjustment to make is if someone has gone all in on previous street, should not consider
    them as another player in the pot, because this affects things like whether we are heads up for example."""
    no_players_in_pot = 0
    try:
        if any(not fold_tracker[pos] for pos in fold_tracker if not stack_tracker_my_turn[pos]):  # anyone in hand with 0 stack (i.e. all in)
            # at least one player is detected to be all-in
            for pos in fold_tracker:
                if not fold_tracker[pos]:
                    if stack_tracker_my_turn[pos] != 0 or chips_detection[pos]:
                        # N.B. if they have bet and are all in (stack=0), then if you think about it, I would consider them in the pot? I think so
                        no_players_in_pot += 1

        else:
            # if no one is all-in, fold_tracker shows the correct number of players in pot
            no_players_in_pot = sum(1 for pos in fold_tracker if not fold_tracker[pos])
    except:
        os.system("echo 'number players in pot could not be calculated please look'")
        os.system("say 'number players in pot could not be calculated please look'")
        breakpoint()

    return no_players_in_pot

def run_this_on_the_flop_app_dot_py(my_position, num_list, suit_list, extra_information, AMHOF,
                                    hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                    street_we_are_on, stack_tracker_start_of_street, streets_completed):

    # Before running my turn stack, check if anyone bet
    chips_detection = detect_chips_in_front_of_players(my_position)

    # Then need to adjust validate stacks, because now we don't have all the stacks and only those
    # who have bet, but then do we even need it?; I think need to adjust validation to
    # account for the fact that we are only capturing stacks of those who have BET.
    stack_tracker_my_turn_on_flop, pot_size, fold_tracker, total_pot_incl_bets = get_stack_sizes_and_pot_size_and_fold_tracker(
        my_position, big_blind, chips_detection=chips_detection, stack_tracker_start_of_street=stack_tracker_start_of_street)
    # dr18_8:51 see logs; often pot is detected as 100X less than it is
    # new_bot_run22 1:16
    # DO NOT move it any further down, or biggest_bet is miscalculated below!
    pot_size = pot_size_adjustment(pot_size, big_blind, total_pot_incl_bets)
    stack_tracker_start_of_street, stack_tracker_my_turn_on_flop = validate_stack_trackers(stack_tracker_start_of_street, stack_tracker_my_turn_on_flop,
                                                                                           my_position, fold_tracker, chips_detection, pot_size, total_pot_incl_bets=total_pot_incl_bets)
    no_players_in_pot = no_players_in_pot_calc(fold_tracker, chips_detection, stack_tracker_my_turn_on_flop)

    guy_to_right_bet_size, has_it_been_three_bet, biggest_bet = False, False, 0
    if any(chips_detection.values()):  # We can skip a lot of the detection if no one bet!
        biggest_bet, has_it_been_three_bet = biggest_bet_calculation(total_pot_incl_bets, pot_size, chips_detection,
                                                                     stack_tracker_start_of_street, stack_tracker_my_turn_on_flop,
                                                                     fold_tracker)

    total_pot_incl_bets = 2.1 if total_pot_incl_bets == 210 else total_pot_incl_bets
    pot_size = 2.1 if pot_size == 210 else pot_size

    if any(chips_detection.values()):
        # Below can easily be calculated by comparing stack sizes as described above
        guy_to_right_bet_size = check_real_bet(biggest_bet, pot_size, stack_tracker_start_of_street,
                                               hand_ratings_flop1_summary, hand_ratings_flop2_summary, my_position,
                                               street_we_are_on, total_pot_incl_bets=total_pot_incl_bets, AMHOF=AMHOF)

    if pot_size > 1000 * big_blind:
        pot_size = pot_size / 100
        print(f'pot size 1000x big blind, dividing it by 100, after division pot_size = {pot_size}')
        logging.info(f'pot size 1000x big blind, dividing it by 100, after division pot_size = {pot_size}')
    if total_pot_incl_bets > 1000 * big_blind:
        total_pot_incl_bets = total_pot_incl_bets / 100
        print(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')
        logging.info(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')
    # Returning pos_of_bettor from this function- it will return a value only if someone bets, then on next street you have
    # more info on whether this person bets again - this is extremely handy if you are in position to them!
    am_i_in_position_to_bettor, pos_of_bettor = False, None
    if guy_to_right_bet_size:
        am_i_in_position_to_bettor, pos_of_bettor = am_i_in_position_to_bettor_calculator(chips_detection,
                                                                                          guy_to_right_bet_size,
                                                                                          my_position=my_position)

    my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker_start_of_street, pot_size,
                                                                                 biggest_bet,
                                                                                 my_position=my_position)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, chips_detection,
                                                                guy_to_right_bet_size)

    AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
    action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_flop1_summary,
                                                                            hand_ratings_flop2_summary,
                                                                            AMHOF, guy_to_right_bet_size,
                                                                            no_players_to_act_ahead_of_me,
                                                                            my_SPR_before_any_betting, extra_information,
                                                                            has_it_been_three_bet,
                                                                            SPR_of_table_not_including_me,
                                                                            my_position, chips_detection, no_players_in_pot,
                                                                            pot_size,
                                                                            am_i_in_position_to_bettor)

    print(f'action_on_flop is {action_on_flop}')

    # Consider check-raise condition
    check_raise_conditions = False
    if action_on_flop == 'BET':
        check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                                pot_size, my_SPR_before_any_betting, guy_to_right_bet_size,
                                                                'flop', check_raise_hand_condition,
                                                                SPR_of_table_not_including_me,
                                                                big_blind, no_players_in_pot)

    if not any(chips_detection.values()):
        bet_check(pot_size, total_pot_incl_bets)

    click_fold_call_bet(action_on_flop, chips_detection, my_position, has_it_been_three_bet,
                        check_raise_conditions_met=check_raise_conditions,
                        guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                        SPR_of_table_not_including_me=SPR_of_table_not_including_me, it_is_my_turn=True,
                        biggest_bet=biggest_bet, pot_size=pot_size, fold_tracker=fold_tracker)

    extra_information['my_on_flop_action'] = action_on_flop
    extra_information['i_bet_on_flop'] = True if action_on_flop == 'BET' else False
    extra_information['opp_bet_on_flop'] = True if (guy_to_right_bet_size and action_on_flop == 'CALL') else False
    extra_information['checked_on_flop'] = True if (not guy_to_right_bet_size and action_on_flop == 'CALL') else False
    extra_information['pos_of_bettor_on_flop'] = pos_of_bettor
    extra_information['pot_size_on_flop'] = pot_size
    extra_information['total_pot_incl_bets_on_flop'] = total_pot_incl_bets
    logging.info('##### FLOP ANALYSIS RESULTS #####')
    logging.info(f'\nflop1, flop2 = {AMHOF.flop1}, {AMHOF.flop2}'
                f'\npot_size = {pot_size} '
                f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
                f'\nbiggest_bet = {biggest_bet} '
                f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
                f'\nstack_tracker_my_turn_on_flop = {stack_tracker_my_turn_on_flop} '
                f'\nchips_detection = {chips_detection} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_flop = {action_on_flop}'
                )

    print(f'\nflop1, flop2 = {AMHOF.flop1}, {AMHOF.flop2}'
          f'\npot_size = {pot_size} '
          f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
          f'\nbiggest_bet = {biggest_bet} '
          f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
          f'\nstack_tracker_my_turn_on_flop = {stack_tracker_my_turn_on_flop} '
          f'\nchips_detection = {chips_detection} '
          f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
          f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
          f'\nfold_tracker = {fold_tracker} '
          f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
          f'\nno_players_in_pot = {no_players_in_pot} '
          f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
          f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
          f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
          f'\nextra_information = {extra_information}'
          f'\n # action_on_flop = {action_on_flop}'
          f'\nflop1, flop2 = {AMHOF.flop1}, {AMHOF.flop2}')
    all_in_likely = False
    if not action_on_flop == 'FOLD':
        all_in_likely = all_in_detection(stack_tracker_my_turn_on_flop, biggest_bet, my_position, guy_to_right_bet_size,
                                         has_it_been_three_bet, action_on_flop, street_we_are_on, streets_completed,
                                         fold_tracker, pot_size)
    return action_on_flop, extra_information, stack_tracker_my_turn_on_flop, all_in_likely


def run_this_on_the_turn_app_dot_py(my_position, num_list, suit_list, extra_information, AMHOF, AMHOT,
                                    hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                    street_we_are_on, stack_tracker_start_of_street, streets_completed):
    biggest_bet = 0
    # Before running my turn stack, check if anyone bet
    chips_detection = detect_chips_in_front_of_players(my_position)

    pos_of_bettor_on_flop = extra_information.get('pos_of_bettor_on_flop')
    stack_tracker_my_turn_on_turn, pot_size, fold_tracker, total_pot_incl_bets= get_stack_sizes_and_pot_size_and_fold_tracker(
        my_position, big_blind, chips_detection=chips_detection, stack_tracker_start_of_street=stack_tracker_start_of_street,
        extra_information=extra_information, street_we_are_on='on_turn')
    # DO NOT move pot_size below biggest_bet calculation below
    pot_size = pot_size_adjustment(pot_size, big_blind, total_pot_incl_bets)
    stack_tracker_start_of_street, stack_tracker_my_turn_on_turn = validate_stack_trackers(stack_tracker_start_of_street, stack_tracker_my_turn_on_turn,
                                                                                           my_position, fold_tracker, chips_detection, pot_size, total_pot_incl_bets=total_pot_incl_bets)
    no_players_in_pot = no_players_in_pot_calc(fold_tracker, chips_detection, stack_tracker_my_turn_on_turn)
    guy_to_right_bet_size, has_it_been_three_bet = False, False

    if any(chips_detection.values()):
        biggest_bet, has_it_been_three_bet = biggest_bet_calculation(total_pot_incl_bets, pot_size, chips_detection,
                                                                     stack_tracker_start_of_street, stack_tracker_my_turn_on_turn,
                                                                     fold_tracker)

        guy_to_right_bet_size = check_real_bet(biggest_bet, pot_size, stack_tracker_start_of_street,
                                               hand_ratings_turn1_summary, hand_ratings_turn2_summary, my_position,
                                               street_we_are_on, total_pot_incl_bets=total_pot_incl_bets, AMHOT=AMHOT)

    if total_pot_incl_bets > 1000 * big_blind:
        total_pot_incl_bets = total_pot_incl_bets / 100
        print(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')
        logging.info(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')
    total_pot_incl_bets = 2.1 if total_pot_incl_bets == 210 else total_pot_incl_bets  # only for old laptop

    # Returning pos_of_bettor from this function- it will return a value only if someone bets, then on next street you have
    # more info on whether this person bets again - this is extremely handy if you are in position to them!
    am_i_in_position_to_bettor, pos_of_bettor = False, None
    if guy_to_right_bet_size:
        am_i_in_position_to_bettor, pos_of_bettor = am_i_in_position_to_bettor_calculator(chips_detection, guy_to_right_bet_size, my_position=my_position)
    my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker_start_of_street,
                                                                                 pot_size, biggest_bet,
                                                                                 my_position=my_position)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, chips_detection,
                                                                guy_to_right_bet_size)
    short_stack_all_in_bet = short_stack_all_in_bet_gen(SPR_of_table_not_including_me, pot_size, biggest_bet,
                                                        my_SPR_before_any_betting, chips_detection, street_we_are_on)

    ATD = AnalyseTurnDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
    action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                                            extra_information, AMHOF, AMHOT, my_SPR_before_any_betting,
                                                                            no_players_to_act_ahead_of_me, guy_to_right_bet_size,
                                                                            has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                            SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position,
                                                                            chips_detection, short_stack_all_in_bet)

    # Add check raise check here
    check_raise_conditions = False
    if action_on_turn == 'BET':
        check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                               pot_size, my_SPR_before_any_betting, guy_to_right_bet_size,
                                                                'turn', check_raise_hand_condition, SPR_of_table_not_including_me,
                                                                big_blind, no_players_in_pot)

    # bot_run40_scenario4, bot_run82_scenario3
    higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
    if extra_information.get('i_bet_on_flop'):
        if my_SPR_before_any_betting <= 0.5 or higest_SPR_of_other_players_in_pot <= 0.5:
            logging.info('SPR between myself and opponent is <= 0.5, and I bet on flop, so going all in on turn regardless of my hand')
            action_on_turn = 'BET'

    print(f'action_on_turn is {action_on_turn}')

    # N.B. if you have a combined equity from both boards of 50% or more, and SPR is <= 1.5, get it in
    # OR if I was aggressor on flop and have anything rated, get it in
    # bot_run75_scenario1 - read the function comments
    if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1 and extra_information.get('i_bet_on_flop'):
        if any(hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary) or any(hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary):
            logging.info('SPR between myself and opponent is <= 1, and I bet on flop, so going all in on turn regardless of my hand')
            action_on_turn = 'BET'

    if not any(chips_detection.values()):
        bet_check(pot_size, total_pot_incl_bets)

    click_fold_call_bet(action_on_turn, chips_detection, my_position, has_it_been_three_bet,
                        check_raise_conditions_met=check_raise_conditions,
                        guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                        SPR_of_table_not_including_me=SPR_of_table_not_including_me, it_is_my_turn=True,
                        biggest_bet=biggest_bet, pot_size=pot_size, fold_tracker=fold_tracker)

    extra_information['i_bet_on_turn'] = True if action_on_turn == 'BET' else False
    extra_information['opp_bet_on_turn'] = True if guy_to_right_bet_size else False
    extra_information['checked_on_turn'] = True if not guy_to_right_bet_size and action_on_turn == 'CALL' else False
    extra_information['pos_of_bettor_on_turn'] = pos_of_bettor
    extra_information['pot_size_on_turn'] = pot_size
    extra_information['total_pot_incl_bets_on_turn'] = total_pot_incl_bets

    logging.info('##### TURN ANALYSIS RESULTS #####')
    logging.info(f'\nturn1, turn2 = {AMHOT.turn1}, {AMHOT.turn2}'
                f'\npot_size = {pot_size} '
                f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
                f'\nbiggest_bet = {biggest_bet} '
                f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
                f'\nstack_tracker_my_turn_on_turn = {stack_tracker_my_turn_on_turn} '
                f'\nchips_detection = {chips_detection} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nstack_tracker_my_turn_on_turn = {stack_tracker_my_turn_on_turn} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nshort_stack_all_in_bet ={short_stack_all_in_bet} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_turn = {action_on_turn}'
                )
    print(f'\nturn1, turn2 = {AMHOT.turn1}, {AMHOT.turn2}'
          f'\npot_size = {pot_size} '
          f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
          f'\nbiggest_bet = {biggest_bet} '
          f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
          f'\nstack_tracker_my_turn_on_turn = {stack_tracker_my_turn_on_turn} '
          f'\nchips_detection = {chips_detection} '
          f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
          f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
          f'\nfold_tracker = {fold_tracker} '
          f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
          f'\nno_players_in_pot = {no_players_in_pot} '
          f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
          f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
          f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
          f'\nshort_stack_all_in_bet ={short_stack_all_in_bet} '
          f'\nextra_information = {extra_information}'
          f'\n action_on_turn = {action_on_turn}')
    all_in_likely = False
    if not action_on_turn == 'FOLD':
        all_in_likely = all_in_detection(stack_tracker_my_turn_on_turn, biggest_bet, my_position, guy_to_right_bet_size,
                                         has_it_been_three_bet, action_on_turn, street_we_are_on, streets_completed,
                                         fold_tracker, pot_size)
    return action_on_turn, extra_information, stack_tracker_my_turn_on_turn, all_in_likely


def run_this_on_the_river_app_dot_py(my_position, num_list, suit_list, extra_information, river1, river2, AMHOF, AMHOT, AMHOR,
                                     my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                     hand_ratings_river1_summary, hand_ratings_river2_summary,
                                     street_we_are_on, stack_tracker_start_of_street, streets_completed):
    biggest_bet = 0
    # Before running my turn stack, check if anyone bet
    chips_detection = detect_chips_in_front_of_players(my_position)

    pos_of_bettor_on_turn = extra_information.get('pos_of_bettor_on_turn')
    stack_tracker_my_turn_on_river, pot_size, fold_tracker, total_pot_incl_bets = get_stack_sizes_and_pot_size_and_fold_tracker(
        my_position, big_blind, chips_detection=chips_detection, stack_tracker_start_of_street=stack_tracker_start_of_street,
        extra_information=extra_information, street_we_are_on='on_river')
    # DO NOT move below biggest_bet calculation below
    pot_size = pot_size_adjustment(pot_size, big_blind, total_pot_incl_bets)
    stack_tracker_start_of_street, stack_tracker_my_turn_on_river = validate_stack_trackers(stack_tracker_start_of_street, stack_tracker_my_turn_on_river,
                                                                                            my_position, fold_tracker, chips_detection, pot_size, total_pot_incl_bets=total_pot_incl_bets)
    no_players_in_pot = no_players_in_pot_calc(fold_tracker, chips_detection, stack_tracker_my_turn_on_river)
    guy_to_right_bet_size, has_it_been_three_bet = False, False

    total_pot_incl_bets = 2.1 if total_pot_incl_bets == 210 else total_pot_incl_bets
    pot_size = 2.1 if pot_size == 210 else pot_size
    if any(chips_detection.values()):
        biggest_bet, has_it_been_three_bet = biggest_bet_calculation(total_pot_incl_bets, pot_size, chips_detection,
                                                                     stack_tracker_start_of_street, stack_tracker_my_turn_on_river,
                                                                     fold_tracker)

        guy_to_right_bet_size = check_real_bet(biggest_bet, pot_size, stack_tracker_start_of_street,
                                               my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                               my_position,
                                               street_we_are_on, total_pot_incl_bets=total_pot_incl_bets, AMHOT=AMHOT)
    if pot_size > 1000*big_blind:
        pot_size = pot_size / 100
        print(f'pot size 1000x big blind, dividing it by 100, after division pot_size = {pot_size}')
        logging.info(f'pot size 1000x big blind, dividing it by 100, after division pot_size = {pot_size}')
    if total_pot_incl_bets > 1000*big_blind:
        total_pot_incl_bets = total_pot_incl_bets / 100
        print(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')
        logging.info(f'total pot incl bets 1000x big blind, dividing it by 100, after division total_pot_incl_bets = {total_pot_incl_bets}')


    am_i_in_position_to_bettor, pos_of_bettor = False, None
    if guy_to_right_bet_size:
        am_i_in_position_to_bettor, pos_of_bettor = am_i_in_position_to_bettor_calculator(chips_detection,
                                                                                          guy_to_right_bet_size,
                                                                                          my_position=my_position)
    my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker_start_of_street,
                                                                                 pot_size, biggest_bet,
                                                                                 my_position=my_position)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, chips_detection,
                                                                guy_to_right_bet_size)
    ARD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2,
                               AMHOF, AMHOT, AMHOR)

    # exploiting inside the analyse function because my hand rating is computed in there
    action_on_river, check_raise_hand_condition = ARD.analyse_my_hand_against_river(my_position,
                                                                                    guy_to_right_bet_size,
                                                                                    extra_information,
                                                                                    AMHOF, AMHOT, AMHOR,
                                                                                    no_players_to_act_ahead_of_me,
                                                                                    my_hand_rating_made_on_board1,
                                                                                    my_hand_rating_made_on_board2,
                                                                                    hand_ratings_river1_summary,
                                                                                    hand_ratings_river2_summary,
                                                                                    has_it_been_three_bet,
                                                                                    no_players_in_pot,
                                                                                    my_SPR_before_any_betting,
                                                                                    SPR_of_table_not_including_me,
                                                                                    am_i_in_position_to_bettor,
                                                                                    pos_of_bettor_on_turn,
                                                                                    chips_detection,
                                                                                    biggest_bet, pot_size)
    higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
    if extra_information.get('i_bet_on_turn'):
        if my_SPR_before_any_betting <= 0.5 or higest_SPR_of_other_players_in_pot <= 0.5:
            logging.info(
                'SPR between myself and opponent is <= 0.5, and I bet on turn, so going all in on river regardless of my hand')
            action_on_river = 'BET'

    # Add check raise check here
    check_raise_conditions = False
    if action_on_river == 'BET':
        check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                                pot_size, my_SPR_before_any_betting,
                                                                guy_to_right_bet_size,
                                                                'river', check_raise_hand_condition,
                                                                SPR_of_table_not_including_me,
                                                                big_blind, no_players_in_pot)

    print(f'action_on_river looks like {action_on_river}')

    if not any(chips_detection.values()):
        bet_check(pot_size, total_pot_incl_bets)

    click_fold_call_bet(action_on_river, chips_detection, my_position, has_it_been_three_bet,
                        check_raise_conditions_met=check_raise_conditions,
                        guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                        SPR_of_table_not_including_me=SPR_of_table_not_including_me, it_is_my_turn=True,
                        biggest_bet=biggest_bet, pot_size=pot_size, fold_tracker=fold_tracker)

    extra_information['my_on_river_action'] = action_on_river
    logging.info('##### RIVER ANALYSIS RESULTS #####')
    logging.info(f'\nriver1, river2 = {AMHOR.river1}, {AMHOR.river2}'
                f'\npot_size = {pot_size} '
                f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
                f'\nbiggest_bet = {biggest_bet} '
                f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
                f'\nstack_tracker_my_turn_on_river = {stack_tracker_my_turn_on_river} '
                f'\nchips_detection = {chips_detection} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_river = {action_on_river}'
                )
    print(f'\nriver1, river2 = {AMHOR.river1}, {AMHOR.river2}'
          f'\npot_size = {pot_size} '
          f'\ntotal_pot_incl_bets = {total_pot_incl_bets} '
          f'\nbiggest_bet = {biggest_bet} '
          f'\nstack_tracker_start_of_street = {stack_tracker_start_of_street} '
          f'\nstack_tracker_my_turn_on_river = {stack_tracker_my_turn_on_river} '
          f'\nchips_detection = {chips_detection} '
          f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
          f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
          f'\nfold_tracker = {fold_tracker} '
          f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
          f'\nno_players_in_pot = {no_players_in_pot} '
          f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
          f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
          f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
          f'\nextra_information = {extra_information}'
          f'\naction_on_river = {action_on_river}')
    all_in_likely = False
    if action_on_river != 'FOLD':
        all_in_likely = all_in_detection(stack_tracker_my_turn_on_river, biggest_bet, my_position, guy_to_right_bet_size,
                                         has_it_been_three_bet, action_on_river, street_we_are_on, streets_completed,
                                         fold_tracker, pot_size)
    return action_on_river, extra_information, stack_tracker_my_turn_on_river, all_in_likely


def fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR, TF, TT,
                                           my_hand_rating_made_on_board1={}, my_hand_rating_made_on_board2={},
                                           my_hand_rating_draw_on_board1={}, my_hand_rating_draw_on_board2={},
                                           hand_ratings_board1_summary={}, hand_ratings_board2_summary={},
                                           response_to_three_bet=None, flop_turn_river_cards_board_1=None,
                                           flop_turn_river_cards_board_2=None,
                                           my_position=None, num_list=[], suit_list=[]):
    """
    Fill my hand rating before it is my turn to act - I only need to know what is on the flop, turn or river
    to fill this in. So it doesn't need to be my turn to act to run this!
    """
    street_we_are_on = determine_on_what_street()
    streets_completed[street_we_are_on] = True
    if street_we_are_on == 'on_flop':
        TF = TheFlop()
        flop1, flop2 = TF.organise_flop()
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(
            extra_information)
        flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = flop1, flop2

    elif street_we_are_on == 'on_turn':
        TT = TheTurn(TF.flop1, TF.flop2)
        turn1, turn2 = TT.organise_turn()
        AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOT.my_hand_ratings_on_both_turns()
        flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = turn1, turn2

    elif street_we_are_on == 'on_river':
        # N.B. for the river I just 'set up' what I have, I don't actually fill in strength of my hands.
        # I also generate what the two river cards are of course.
        # Keep in mind this is done before it is my turn to act in most cases.
        TR = TheRiver(TF.flop1, TF.flop2, TT.turn1, TT.turn2)
        river1, river2 = TR.organise_river()
        flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = river1, river2
        AMHOR = FillMyHandOnRiver(num_list, suit_list, river1, river2, AMHOT, AMHOF)
        (my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
         hand_ratings_board1_summary, hand_ratings_board2_summary) = AMHOR.my_hand_ratings_on_both_rivers()

    return my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
        hand_ratings_board1_summary, hand_ratings_board2_summary, \
        flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, streets_completed, \
        AMHOF, AMHOT, AMHOR, TF, TT


def check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
    latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])
    if street_to_num_mapper[street_we_are_on] < latest_street:
        print('previous_street_detected, FOLDING hand and moving to next one')
        logging.info('previous_street_detected, FOLDING hand and moving to next one')
        return True
    return False


def analyse_current_street(my_position, num_list, suit_list, streets_completed, street_we_are_on, action, extra_information,
                           my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           street_to_num_mapper, AMHOF, AMHOT, AMHOR, stack_tracker_start_of_street):
    """
    N.B. if previous_street is detected or pre_flop_edge_case has been hit, you don't wan to
    fold your current hand, instead you want to just return and run your bot from the start again!
    """
    if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
        return 'FOLD', {}, 'previous_street_detected'
    stack_tracker_my_turn = None
    while streets_completed[street_we_are_on]:
        # We only break out of this for loop when a NEW street is detected;
        # whether it is a street ahead, or a street behind (new hand entirely)
        if is_it_my_turn_to_act():
            street_we_are_on = determine_on_what_street()

            if stack_tracker_my_turn:
                # This will be true if it is my turn to act twice, e.g. if someone after me bet or raised and it
                # comes back to me to act, then this ensures I have the latest stack_tracker
                stack_tracker_start_of_street = stack_tracker_my_turn

            # In here it is my turn and I will act, i.e. BET/CALL/FOLD/CHECK
            action, extra_information, stack_tracker_my_turn, all_in_detected = go_to_the_right_street(my_position,
                                                                                                       num_list,
                                                                                                       suit_list,
                                                                                                       action,
                                                                                                       street_we_are_on,
                                                                                                       extra_information,
                                                                                                       my_hand_rating_made_on_board1,
                                                                                                       my_hand_rating_made_on_board2,
                                                                                                       hand_ratings_board1_summary,
                                                                                                       hand_ratings_board2_summary,
                                                                                                       flop_turn_river_cards_board_1,
                                                                                                       flop_turn_river_cards_board_2,
                                                                                                       AMHOF, AMHOT,
                                                                                                       AMHOR,
                                                                                                       stack_tracker_start_of_street,
                                                                                                       streets_completed)

            if all_in_detected:
                return 'FOLD', {}, 'all_in_detected'

            if action == 'FOLD':
                return 'FOLD', extra_information, 'folding_to_a_bet'
            street_we_are_on = determine_on_what_street()
            if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
                return 'FOLD', {}, 'previous_street_detected'

        # New street detected
        street_we_are_on = determine_on_what_street()
        if not streets_completed[street_we_are_on]:
            print(f'Next street detected, streets_completed looks like: {streets_completed}')
            logging.info(f'Next street detected, streets_completed looks like: {streets_completed}')
            return action, extra_information, False

        # If previous street detected it means new hand begun, so fold and move on
        street_we_are_on = determine_on_what_street()
        if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
            return 'FOLD', {}, 'previous_street_detected'

    return action, extra_information, False


def get_stack_tracker_first_time_on_street(second_attempt=False):
    """This code was in run_new_hand, separating it for clarity."""
    first_street_stacks = []

    big_ss = 'big_ss' if not second_attempt else 'big_ss_back_up'

    # (LEFT, UPPER, RIGHT, LOWER).
    stack_segments = [(278, 934, 362, 965),
                      (0, 644, 78, 670),
                      (47, 248, 118, 273),
                      (286, 14, 358, 39),
                      (526, 248, 598, 273),
                      (572, 643, 647, 672),
                      ]
    image_all_stacks = Image.open(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/{big_ss}.png")
    # image_all_stacks.show()
    for pos, stack_position in enumerate(stack_segments, 1):
        # if pos == 1:
        # start with my stack and go round clockwise
        cropped_im = image_all_stacks.crop(stack_position)
        # cropped_im.show()

        cropped_im.save(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png")
        cropped_im_path = f"{sys.path[0]}/photo_dump/screenshots_of_stacks/stack{pos}.png"
        im = Image.open(cropped_im_path)
        new_im = im.resize((140, 45))
        current_stack = pytesseract.image_to_string(new_im, config='--psm 6')
        # new_im.show()

        if current_stack:
            # Everytime pytesseract is used to read numbers from image, it will add a /n to the end
            current_stack = current_stack[:len(current_stack) - 1]
        else:
            # Need to fill each place in current stack with something because I rely on it
            # when filling in the stacks of each player later
            current_stack = ''
        first_street_stacks.append(current_stack)

    # In the first attempt at getting the stacks sometimes it detects something completely gibberish, but
    # it is always full of Letters when this happens and no numbers detected
    # If more than 2 chars detected or no numbers detected, re-do detection a second time, then raise error
    # TODO: N.B. we don't have access to fold_tracker, so any stacks detected as '' is someone folded, so allow it
    for pos,stack in enumerate(first_street_stacks):
        if stack == '':
            first_street_stacks[pos] = 0
            continue
        if not any([char.isnumeric() for char in stack]):
            first_street_stacks[pos] = 0
            continue
        # sometimes there is somthing extra like '63.64-' ; so change it to '63.64'
        one_to_nine_string_and_dec = '1234567890.'
        if not all([char in one_to_nine_string_and_dec for char in stack]) and any([char in one_to_nine_string_and_dec for char in stack]):
            stack = [char for char in stack if char in one_to_nine_string_and_dec]
            stack = ''.join(stack)

        if sum([char != '.' and not char.isnumeric() for char in stack]) >= 2 or not any([char.isnumeric() for char in stack]):
            if not second_attempt:
                print(f'first_street_stacks could not be detected first time, looks '
                        f'like this the FIRST time: {first_street_stacks}, trying to detect a second time')
                logging.info(f'first_street_stacks could not be detected first time, looks '
                            f'like this the FIRST time: {first_street_stacks}, trying to detect a second time')
                first_street_stacks = get_stack_tracker_first_time_on_street(second_attempt=True)
                break
            else:
                print(f'tried to detect first_street_stacks twice but could not, looks '
                      f'like this the second time: {first_street_stacks}, raising exception')
                logging.info(f'tried to detect first_street_stacks twice but could not, looks '
                      f'like this the second time: {first_street_stacks}, raising exception')
                raise Exception(f'tried to detect first_street_stacks twice but could not, looks '
                                f'like this the second time: {first_street_stacks}, raising exception')
    if len(first_street_stacks) != 6:
        print(f'first_street_stacks in app.py does not have 6 items, looks like {first_street_stacks}')
        logging.info(f'first_street_stacks in app.py does not have 6 items, looks like {first_street_stacks}')
        breakpoint()
    print(f'first_street_stacks looks like: \n{first_street_stacks}')
    logging.info(f'first_street_stacks looks like: {first_street_stacks}')
    return first_street_stacks


# I am passing in the below arguments just for unit testing
def run_new_hand(extra_information={},
                 streets_completed = {},
                 my_hand_rating_made_on_board1=0, my_hand_rating_made_on_board2=0, my_hand_rating_draw_on_board1=0, my_hand_rating_draw_on_board2=0,
                 hand_ratings_board1_summary={}, hand_ratings_board2_summary={},
                 flop_turn_river_cards_board_1=None, flop_turn_river_cards_board_2=None,
                 AMHOF=None, AMHOT=None, AMHOR=None,
                 num_list=[],
                 suit_list=[],
                 my_position=6,
                 street_to_num_mapper = {'first_run': -1, 'pre_flop_play': 0, 'on_flop': 1, 'on_turn': 2, 'on_river': 3},
                 TF=None, TT=None):

    # Our hand should be live here
    # For each hand, we are inside this while loop and don't break out until new hand is detected
    while True:
        action = None
        street_we_are_on = determine_on_what_street()
        while street_we_are_on not in ('on_flop', 'on_turn', 'on_river'):
            street_we_are_on = determine_on_what_street()
            print('we are not on flop turn or river street, so sleeping for a second')
            time.sleep(0.5)

        latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])

        # We jump into this while statement once we have filled in out current hand and we stay in this while statement until we are in a different street.
        # We do this because if it is our turn to act twice but in the same street, then we don't need to run fill_my_hand again,
        # simply run analyse_my_hand...
        while streets_completed[street_we_are_on]:
            street_we_are_on = determine_on_what_street()
            if street_to_num_mapper[street_we_are_on] > latest_street:
                print('moving on to next street')
                logging.info('moving on to next street')
                break
            # Previous street detected, FOLD and start a new hand
            if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
                return 'end_of_current_hand_previous_street_detected_so_new_hand'

            if is_it_my_turn_to_act():
                action, extra_information, end_hand_reason = analyse_current_street(my_position, num_list, suit_list, streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                                                                                   my_hand_rating_made_on_board2, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                   flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_to_num_mapper,
                                                                                   AMHOF, AMHOT, AMHOR, stack_tracker_start_of_street)
                # N.B. For pot_size anf stack_tracker in argument above this line should always be filled,
                # if not, something wrong with the flow of my code and I need review, so it is a non-issue
                if end_hand_reason:
                    # If previous street detected, you don't want to fold ur current hand,
                    # you just want to re-run bot from start
                    print(f'ending current hand because: {end_hand_reason}')
                    logging.info(f'ending current hand because: {end_hand_reason}')
                    return end_hand_reason

        # Fill in strength of my hand on each street; we run through here if it is our first time on this street
        if not streets_completed[street_we_are_on]:

            # static information; running all the coordinates scripts
            my_position, num_list, suit_list = generate_print_and_log_static_info()

            # FIRST DETECTION OF STACK_TRACKER
            big_ss = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss.png",
                                          region=(588, 448, 810, 1030))
            # big_ss.show()
            time.sleep(0.1)
            # Take a second ss in case one of stacks cannot be detected in first ss
            big_ss_back_up = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/screenshots_of_stacks/big_ss_back_up.png",
                                                  region=(588, 448, 810, 1030))
            first_street_stacks = get_stack_tracker_first_time_on_street()

            stack_tracker_start_of_street, pot_size, fold_tracker, total_pot_incl_bets = get_stack_sizes_and_pot_size_and_fold_tracker(
                my_position, big_blind, first_run_stacks=first_street_stacks, first_time_on_street=True)

            (my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
             my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
            hand_ratings_board1_summary, hand_ratings_board2_summary,
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on,
            streets_completed,
            AMHOF, AMHOT, AMHOR, TF, TT) = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR, TF, TT,
                                                                          num_list=num_list, suit_list=suit_list, my_position=my_position)

            print(f'finished filling in my hand rating on street: {street_we_are_on}, waiting for my turn to act.')


def generate_print_and_log_static_info():
    # generate static information
    my_position = take_ss_and_determine_position()
    num_suit_list_generator = generate_num_list_from_my_hand()
    num_list = num_suit_list_generator[0]
    suit_list = num_suit_list_generator[1]

    logging.info(f"\nmy_position = {my_position}"
                f"\nnum_list = {num_list}"
                f"\nsuit_list = {suit_list}"
                f"\nbig_blind = {big_blind}")
    return my_position, num_list, suit_list


while True:
    # We only want to ask for big_blind input ONCE
    try:
        big_blind = float(big_blind)
    except:
        big_blind = float(input("Enter what the big blind is: "))

    if check_if_my_cards_are_live():
        print('#################### NOW STARTING A NEW HAND ###############')
        try:
            reason_for_ending_hand = run_new_hand(num_list=[],
                                                   suit_list=[],
                                                   my_position=None,
                                                   streets_completed={'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True})  # ENTRY POINT!!!!
            # Higher up, depending on why we have ended the hand, it may have already clicked fold!
            # So you don't want to click it again, instead you just want to wait for new hand,
            # which is what this function will do automatically, by running check_if_my_cards_are_live()
            if reason_for_ending_hand in ('end_of_current_hand_previous_street_detected_so_new_hand',
                                          'end_of_current_hand_we_folded_after_analyse_current_street',
                                          'previous_street_detected',  # if previous street detected we are on next street so NO clicking needed!
                                          'folding_to_a_bet',
                                          'all_in_detected'):
                pass
            else:
                click_fold_call_bet('FOLD', 10, 1, {},
                                    it_is_my_turn=False)

        except ValueError:
            # We arrive here from misdetecting flop/turn/river cardsl; when we are all in, we throw a ValueError so it is captured here
            print('we are all in and the board is being run out, no need to throw exception from board misdetect')
            logging.info('we are all in and the board is being run out, no need to throw exception from board misdetect')

        except Exception as err:
            tb = traceback.extract_tb(err.__traceback__)[-1]
            func_name = tb.name
            os.system("echo 'An error has been hit, folding hand and re-starting the bot!!'")
            os.system("say 'An error has been hit, folding hand and re-starting the bot!!'")
            print(f'Exception in code hit, it looks like: {err}')  ### remove these two lines, once below works
            logging.error(f'Exception in code hit, it looks like: {err}')
            filename = tb.filename
            line = tb.lineno
            print(f"Exception in {filename} at line {line} in function {func_name}: {err}")
            logging.error(f"Exception in {filename} at line {line} in function {func_name}: {err}")
            click_fold_call_bet(big_blind, 'FOLD', 10, 1, {},
                                it_is_my_turn=False)

    else:
        time.sleep(2)


# BELOW IS TO HELP TRACK TIMING OF FUNCTIONS
# start_time = time.time()
# end_time = time.time()
# print(f'RPF above and pre_flop_action takes {round(end_time-start_time)}, "seconds")')
