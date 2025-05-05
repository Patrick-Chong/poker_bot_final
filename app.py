from all_steps_with_coordinates_laptop_only.step_1_my_button.my_button import MyPositionClass
from all_steps_with_coordinates_laptop_only.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
from all_steps_with_coordinates_laptop_only.step_2_my_hand.generate_num_and_suit_list import generate_num_list_from_my_hand
from all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import FlopTurnRiver
from all_steps_with_coordinates_laptop_only.step_3_stack_sizes.my_stack import get_stack_sizes
from all_steps_with_coordinates_laptop_only.step_5_how_muchbet_and_in_pot.pot_size_and_action_behind import PotSizeAndActionBehindMe
from all_steps_with_coordinates_laptop_only.step_6_number_of_players_in_pot.num_of_players_in_pot import PlayersLeftInPot
from all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
from all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards import TheFlop, TheTurn, TheRiver
from all_steps_with_coordinates_laptop_only.step_9_plaque_detection.plaque_detection import get_plaques
from all_steps_with_coordinates_laptop_only.step_10_chips_detection.detect_chips import CheckChips
from all_steps_with_coordinates_laptop_only.step_11_CLICKING.CLICKING import click_fold_call_bet

from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop import RunPreFlop, ShouldWePlayThisPreFlopHand
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision

import os
import sys
import pyautogui
from PIL import Image


cc = CheckChips()
ftr = FlopTurnRiver()
rfot = MyPositionClass()
check_my_turn_to_act = IsItMyTurnToAct()
plip = PlayersLeftInPot()
import time
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


def do_nothing_just_wait():
    count = 0
    while True:
        time.sleep(1)
        count += 1
        print(f'doing nothing for {count} second')
        if count == 20:
            break


def bot_detection():
    """Function will run in the background and every 5 second scan a part of the
    screen to see if it is totally black - if so it will make a noise"""
    while True:
        screenshot1 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/bot_detection1.png", region=(
            500, 460, 40, 40))
        # screenshot2 = pyautogui.screenshot(f"{sys.path[0]}/photo_dump/bot_detection2.png", region=(
        #     1350, 460, 40, 40))
        bot_detection_image1_path = f"{sys.path[0]}/photo_dump/bot_detection1.png"
        # bot_detection_image2_path = f"{sys.path[0]}/photo_dump/bot_detection2.png"
        # screenshot1.show()
        # screenshot2.show()

        ss1 = Image.open(bot_detection_image1_path)
        pixels = list(ss1.getdata())
        # black pixels, the RGB values are extremely close to each other
        black_pixel_count = 0
        for pixel in pixels:
            R,G,B,C = pixel
            if abs(R - G) + abs(G - B) <= 10:
                black_pixel_count += 1

        if black_pixel_count / len(pixels) >= 0.9:
            os.system("echo 'SOLVE BOT PUZZLE PLEASE!'")
            os.system("say 'SOLVE BOT PUZZLE PLEASE!'")
            logging.exception('Bot detection hit!!')
            print(f'Bot detection hit!!')

        time.sleep(6)


def calculate_no_players_to_act(fold_tracker, my_position, player_plaques):
    """Simply calcs how many players have NOT folded between myself and the button.

    LATER ADDING:
    - If no one bet, no_players_to_act_ahead_of_me should just be number of players between
    me and button going clockwise.

    - If someone has BET, then there is more to the calculation.
    Need to add all those that have checked between the button and the person who BET!
    To calculate no_players_to_act_ahead_of_me:
        Find first player with orange plaque from me going anti-clockwise.
        Then no_players_to_act_ahead_of_me are the number of players between me and the guy going clockwise!
        All the players who haven't folded that is.

    """
    no_of_players_to_act_ahead_of_me = 0
    # If not one BET
    if not any(player_plaques[plaque] =='orange' for plaque in player_plaques):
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
        while player_plaques[potential_orange] != 'orange':
            potential_orange -= 1
            if potential_orange == 0:
                potential_orange = 6
        # potential_orange points to the position of player with orange plaque going anti-clockwise form me
        if my_position < potential_orange:
            positions_between_me_and_orange = [i for i in range(my_position + 1, potential_orange)]
            for position in positions_between_me_and_orange:
                if not fold_tracker[position]:
                    no_of_players_to_act_ahead_of_me += 1
            return no_of_players_to_act_ahead_of_me
        else:
            # e.g. I am position 6 and orange is position 2
            pos_tracker_me_to_orange = my_position + 1
            if pos_tracker_me_to_orange == 7:
                pos_tracker_me_to_orange = 1
            while pos_tracker_me_to_orange != potential_orange:
                no_of_players_to_act_ahead_of_me += 1
                pos_tracker_me_to_orange += 1
                if pos_tracker_me_to_orange == 7:
                    pos_tracker_me_to_orange = 1

            return no_of_players_to_act_ahead_of_me


def am_i_in_position_to_bettor_calculator(player_plaques, no_players_in_pot, fold_tracker, guy_to_right_bet_size,
                                          my_position=None):
    """
    To calculate this, I need to check between me and the button, going backwards
    if there is an orange, if there is then I am IP to the person betting
    otherwise I am OOP.

    Actually if there are two oranges, it could be that someone behind me bet, I called,
    then someone ahead of me raised!
    But when it comes back to me the above still holds true! it will still be the
    first guy to me left with orange plaque that I need to be concerned with to determine
    if I am in position to them.

    N.B. TO BE CLEAR, this calculates if I am in position of the bettor on the CURRENT STREET.
    Because it is often useful to know if I am in position of bettor of previous street, but I will
    do that in another function.

    N.B. ALSO, if no one has bet, then return False! - the way I use the variable returned by
    this function is to check if I am in position, then I am betting. So if no one has bet,
    return False. FYI I use it like this:
    """
    if guy_to_right_bet_size:
        potential_orange = my_position -1
        if potential_orange == 0:
            potential_orange = 6
        while player_plaques[potential_orange] != 'orange':
            potential_orange -= 1
            if potential_orange == 0:
                potential_orange = 6
        # potential_orange points to the position of the first orange
        # plaque found going anti-clockwise
        if potential_orange > my_position:
            return False
        else:
            return True
    else:
        return False


def my_SPR_calculator(stack_tracker, has_it_been_three_bet,
                      pot_size, total_pot_including_bets,
                      player_plaques, guy_to_right_bet_size,
                      fold_tracker,
                      my_position=None):
    """
    V IMPORTANT TO NOTE:
    If it has NOT been three bet, then calculate my_SPR as my_stack divided by pot.
    If it has been three-bet then calculate it as my_stack divided by pot * 4.

    I make a distinction between my_SPR and my_SPR_before_betting.
    In a lot of cases I code that if my_SPR <= 1 and I have anything then just get it in.
    But let's say an early position bet and there are 5 callers, my_SPR would be very low.
    So I want to use my_SPR_before_betting.
    The former is used more for pot odds calculation.

    For SPR of opponents:
    I want to only calculate SPR of those in the hand who have not folded.
    But be careful because I reference this as numbers so cannot be False/True.
    I think I can default SPR of those who have folded to 0-> just need to remember that I am doing this.
    Because the only reason for this now is to see the max SPR of others in pot to make decisions.

    (R)!!! / N.B. Consider the below carefully when calculating SPR of opponents;
    What do I really want to know when I calculate SPR of opps when it has been 3-bet?
    I want to know what opponent SPR is before any betting in ALL CASES, I believe.

    Moreover, if it has been three_bet, I am careful anyway in the logic of my code.
    What I want to avoid is the situation where it detects that our SPR <= 1.5, when in
    actual numbers stacks are larger.

    So if it is BET or three_bet the SPR will be calculated as what the opp bet + their stack size
    divided by the pot.

    i.e. in all cases the SPR_of_opp is their overall stack (including any of their bets) / pot_size.

    The issue is with 3-betting, hard to calculate correctly the stacks of the two oranges, because
    one of them would have bet and the next would have raised.
    So the bet_amount will point at larger amount.
    (R)!!!
    But this is very important because sometimes I bet with mediocre hand in position, and would fold to genuine three_bet.
    So in fact assuming the bet amount is the larger amount inflates the SPR!
    Which would make me only continue with stronger hands!

    N.B. If you are worried about not catching the situation where if you say bet 1SPR and opp raises to 1.5SPR and
    they are all in, look at the function check_real_raise().
    I do check if it is a 'legit' raise, if not I call it, and consider it as a call rather than raise.

    Added later, NOTE: if someone is all-in their stack is 0, so if you do any calculation with it -> SPR=0.
    So adjusting this if someone is all in, so that it doesn't end up as SPR=0.
    """
    # If not one bet, more reliable to use total_pot_including_bets because of others
    # go all in, the pot_size moves up a bit and there are like 3 numbers;
    # see bot_run22 the first scenario in the video.
    pot_size = total_pot_including_bets if not guy_to_right_bet_size else pot_size

    number_of_callers_in_pot = sum(player_plaques[pos] in ('green', 'pink', 'orange') for pos in player_plaques)
    number_of_callers_in_pot = number_of_callers_in_pot - 1 if number_of_callers_in_pot >= 2 else number_of_callers_in_pot

    # if only one bettor and no callers, then set number_of_callers_in_pot = 0
    # See above I take one away in number_of_callers_in_pot to account for one of the bettors, but if there is only one
    # And no callers, then number_of_callers_in_pot should be 0
    if sum(player_plaques[pos] in ('pink', 'orange') for pos in player_plaques) == 1 and not any(player_plaques[pos] == 'green' for pos in player_plaques):
        number_of_callers_in_pot = 0

    # bet_amount calculates the amount people have bet; for 3-bet it is not accurate but it does the job well
    # and inflates SPR's which is better than setting them lower as I'll play tighter.
    bet_amount = (total_pot_including_bets - pot_size) - (number_of_callers_in_pot * pot_size)

    # helper when someone bets/3-bts
    SPR_of_table_not_including_me = dict()
    # REMINDER: DO NOT INCLUDE MY SPR!!! V IMPORTANT
    # because I use this to calculate higest_SPR_of_other_players_in_pot, and this should NOT include me!

    # Calculate SPR of others not including me when there is a bet and raise
    # N.B. if 3-bet SPR's will be shallow and I don't
    if has_it_been_three_bet:
        for opp in stack_tracker:
            if fold_tracker[opp] or (stack_tracker[opp] == 0 and not player_plaques[opp] == 'pink'):  # if opp is ALL-IN don't set their SPR to 0
                SPR_of_table_not_including_me[opp] = 0
            elif opp != my_position:  # don't include my stack in there VERY IMPORTANT NOT TO INCLUDE MINE
                if player_plaques[opp] in ('orange', 'green', 'pink'):
                    SPR_of_table_not_including_me[opp] = (stack_tracker[opp] + bet_amount) / pot_size
                else:
                    SPR_of_table_not_including_me[opp] = stack_tracker[opp] / pot_size

    # Calculate SPR of others not including me when there is just a bet
    elif guy_to_right_bet_size and not has_it_been_three_bet:
        for opp in stack_tracker:
            if fold_tracker[opp] or (stack_tracker[opp] == 0 and not player_plaques[opp] == 'pink'):
                SPR_of_table_not_including_me[opp] = 0
            elif opp != my_position:  # don't include my stack in there
                if player_plaques[opp] in ('orange', 'green', 'pink'):
                    SPR_of_table_not_including_me[opp] = (stack_tracker[opp] + bet_amount) / pot_size if stack_tracker[opp] != 0 else bet_amount / pot_size
                else:
                    SPR_of_table_not_including_me[opp] = stack_tracker[opp] / pot_size

    else:
        for opp in stack_tracker:
            try:
                # N.B. Edge case, if no one bet pot_size and total_pot_including_bets should be the same
                # HOWEVER, if someone is all in pot_size moves positions!!! - so use total_pot_including_bets
                SPR_of_table_not_including_me[opp] = stack_tracker[opp] / total_pot_including_bets
            except:
                os.system("echo 'hit a breakpoint'")
                os.system("say 'hit a breakpoint'")
                breakpoint()

    # V IMP, set my SPR to 0 in SPR_of_table_not_including_me, because I use this to
    # calculate higest_SPR_of_other_players_in_pot
    SPR_of_table_not_including_me[my_position] = 0

    if has_it_been_three_bet:
        return (stack_tracker[my_position] / pot_size), (stack_tracker[my_position] / pot_size), SPR_of_table_not_including_me
    else:
        return (stack_tracker[my_position] / pot_size), (stack_tracker[my_position] / pot_size), SPR_of_table_not_including_me


def are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                   pot_size, my_SPR, my_SPR_before_any_betting, stack_tracker, guy_to_right_bet_size,
                                   street_we_are_on, check_raise_hand_condition, SPR_of_table_not_including_me,
                                   big_blind, no_players_in_pot):
    """
    Calculations below on when to check-raise ON THE TURN;
    (To guide this calculation, ON TURN I want to check-raise such that if opponent calls,
     on the next street they have <= 1 SPR on the river).

     And I should bet out if on the river <= SPR.

     Calculations:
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
    So I will say that if pot_size >= 12 * big_blind, then do not check-raise and BET instead.
    """
    higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

    if not check_raise_hand_condition:
        # means my hand isn't strong enough or isn't a hand I want to check-raise get it in with.
        return False
    if not no_players_to_act_ahead_of_me:
        # I am last so check raising not possible
        return False
    if guy_to_right_bet_size:
        # if someone behind me bets, I am just three-betting if I have strong hand
        # so check raise does not apply here. Just 'BET' will raise it.
        return False
    if pot_size >= 12 * big_blind:
        # See note above, pot_size is big enough to justify betting rather than check raising.
        return False
    if no_players_in_pot >= 2 and no_players_to_act_ahead_of_me <= 1:
        # see bot_run42_flop_scenario_10
        return False

    if street_we_are_on == 'flop' and (my_SPR_before_any_betting >= 12 and higest_SPR_of_other_players_in_pot >= 12):
        print('##### CHECK RAISE CONDITIONS ARE MET ON FLOP######')
        logger.info('##### CHECK RAISE CONDITIONS ARE MET ON FLOP######')
        return True

    if (street_we_are_on == 'turn' and (4 < my_SPR_before_any_betting and my_SPR_before_any_betting < 13.5) and
            (4 < higest_SPR_of_other_players_in_pot and higest_SPR_of_other_players_in_pot < 13.5)):
        print('##### CHECK RAISE CONDITIONS ARE MET ON TURN######')
        logger.info('##### CHECK RAISE CONDITIONS ARE MET ON TURN######')
        return True

    # I've made up 2 but can change it. I think it makes sense
    if street_we_are_on == 'river' and (my_SPR_before_any_betting >= 2 and higest_SPR_of_other_players_in_pot >= 2):
        print('##### CHECK RAISE CONDITIONS ARE MET ON RIVER######')
        logger.info('##### CHECK RAISE CONDITIONS ARE MET ON RIVER######')
        return True

    return False


def check_real_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection, stack_tracker,
                   hand_ratings_board1_summary, hand_ratings_board2_summary, no_players_in_pot):
    """This function will check if someone bet < 30% pot, as I will treat this as a check.
       It will account for the fact that if others called behind the bet.

       The only thing that can still be misdetected is if someone with orange hair called (so will have chips in
       front of them) but plaque_detection registers it as a BET.

       Sometimes issues when fake bet detected, I called, then there is a raise behind me.
       THen I call that raise because it detects it as not a real raise.
       Quite complicated, so if I have nothing rated, then even if FAKE BET, treat it as a real bet.
    """
    # Just to inform me that someone's plaque is detected as orange when they have not BET!
    if any(player_plaques[pos]=='orange' for pos in player_plaques if not chips_detection[pos]):
        os.system("echo 'Orange plaque detected but no one bet!'")
        os.system("say 'Orange plaque detected but no one bet!'")
        logger.info('Orange plaque detected but no one bet!')

    if not any(chips_detection[plyr_chips] for plyr_chips in chips_detection):
        return False
    number_of_bettors_and_callers = sum(player_plaques[pos] in ('green', 'pink', 'orange') for pos in player_plaques)
    number_of_bettors_and_callers = number_of_bettors_and_callers - 1 if number_of_bettors_and_callers > 2 else number_of_bettors_and_callers

    # issue sometimes when pot_size misdetected as 210.0 and total_pot_size as 4.2
    # total_pot_inc_bets should never be less than pot_size
    # TODO: need to correct this - this is just a temp fix, it is crucial this is right
    # TO CALCULATE gut_to_right_bet_size and has_it_been_three_bet
    if total_pot_including_bets < pot_size:
        return True

    # See bot_run97 scenario1 on turn
    # bot_run97 scenario1 on river
    # Contrary to doing it just heads up: bot_run97 50:18 - but I would have lost the pot
    # If someone bet and they are all-in and the bet size is 50% or less of pot, treat it like a check
    # TODO: should I keep it just heads only? - it is only in later streets heads up that i've come across this so far
    if (total_pot_including_bets - pot_size) <= pot_size * 0.5 and any(player_plaques[plq]=='pink' for plq in player_plaques):
        if no_players_in_pot == 2 or all(player_plaques[plq] in ('grey', 'pink') for plq in player_plaques if plq != my_position):
            logger.info('someone went all-in for less than 50% pot, so I am not considering it a bet')
            return False

    # bot_run73 1:26; opponent is all-in for 2.16 and total_pot_inc_bet is 68.65
    # but since others already all in it could not read pot_size amount, but total_pot_size_inc_bet
    # is still in same position - ALWAYS, so use this.
    # NAHHH can't do it with the above
    # HOWEVER, I can do it with my stack!!!! if my_stack is say 10 or 20% of total_pot_incl_bets, then just get it in?
    # Can change later but I'm coding this for now.
    if stack_tracker.get(my_position) <= 0.20 * total_pot_including_bets:
        logger.info(f' Detected my stack is less than 20% on the river, calling ANY BETS.')
        return False  # by treating it as a Fake bet it will call if someone bets

    # Check if anyone bet, and if so if it is a real BET
    total_bet_amount = total_pot_including_bets - pot_size
    how_much_each_player_bet = 0
    if number_of_bettors_and_callers:
        how_much_each_player_bet = total_bet_amount / number_of_bettors_and_callers
    if how_much_each_player_bet:
        logger.info(f'# how_much_each_player_bet is {how_much_each_player_bet}')
        if how_much_each_player_bet > 0.3 * pot_size:
            print('# Real bet detected')
            logger.info('# Real bet detected')
            return True
        else:
            if not any(hand_ratings_board1_summary[rated] for rated in hand_ratings_board1_summary) and not any(hand_ratings_board2_summary[rated] for rated in hand_ratings_board2_summary):
                print('# Fake bet detected, but I have nothing rated so setting it as real BET and FOLDING')
                logger.info('# Fake bet detected, but I have nothing rated so setting it as real BET and FOLDING')
                return True
            print('# Fake bet detected')
            logger.info('# Fake bet detected')
            return False
    return False


def check_real_three_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection,
                         no_players_in_pot):
    """
    Initially I considered number of orange and pink plaques.

    But in fact we don't need a count of these, we can work out from pot_size and
    total_bets_incl_bets and number of callers/bettors whether it has been 3-bet.
    By considering pink/orange plaques as bettors.

    Want to add a special case where if I bet and someone raises, all in for example,
    And it isn't much more than mine, then it's not 3-bet.
    And same thing if someone else bets and another raise all-in if amount is not big.
    BUT I THINK BELOW CALCULATION ACCOUNTS FOR THIS!!!
    """
    # If there are two oranges, including mine, then either I raised or someone else did
    if chips_detection[my_position] == 'orange' and any(chips_detection[opp] for opp in chips_detection if player_plaques[opp] in ('orange', 'pink')):
        # See bot_run97_scenario5 on turn, I bet someone raised it 3.3X, I expect a call bot folds as it considers it 3-bet
        # So adding something special here that if hu and guy three-bets and is all in and bet is <= 4, then call
        # I set it to just a BET rather than 3-bet so that I call!
        # TODO: add to fold if we are on river? As bet might be much bigger than other streets
        if no_players_in_pot == 2 and any(player_plaques[plq]=='pink' for plq in player_plaques):
            if total_pot_including_bets <= 4 * pot_size + 2 * pot_size:  # 2 * pot_size is because one pot_size is mine and the other is what is in the pot already
                return False

        if total_pot_including_bets >= (pot_size * 2.5) + pot_size:
            return True

    # if I have orange plaque and there is another orange plaque out there -> set has_it_been_three_bet=True
    if player_plaques[my_position] == 'orange' and sum(player_plaques[pos] in ('pink', 'orange') for pos in player_plaques) >= 2:
        return True

    number_of_bettors_and_callers = sum(player_plaques[pos] in ('green', 'pink', 'orange') for pos in player_plaques)
    number_of_bettors_and_callers = number_of_bettors_and_callers - 1 if number_of_bettors_and_callers >= 2 else number_of_bettors_and_callers
    if not number_of_bettors_and_callers:
        return False
    if total_pot_including_bets >= (pot_size * 3) + (number_of_bettors_and_callers * pot_size):
        logger.info('\n# real 3-bet detected')
        logger.info(f'\n# number_of_bettors_and_callers detected is: {number_of_bettors_and_callers}')
        logger.info(f'\n# total_pot_including_bets is: {total_pot_including_bets}')
        logger.info(f'\n# pot_size is: {pot_size}')
        return True
    return False


def go_to_the_right_street(action, street_we_are_on, extra_information,
                           my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           AMHOF, AMHOT, AMHOR):

    if street_we_are_on == 'pre_flop_play':
        print('Running analysis pre_flop to see what action to take')
        # logger.info('Running analysis pre_flop to see what action to take')
        action, extra_information = run_this_on_pre_flop_app_dot_py(my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, street_we_are_on)

    elif street_we_are_on == 'on_flop':
        print('Running analysis on_flop to see what action to take')
        # logger.info('Running analysis on_flop to see what action to take')
        action, extra_information = run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
                                                                    hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                    street_we_are_on)
    elif street_we_are_on == 'on_turn':
        print('Running analysis on_turn to see what action to take')
        # logger.info('Running analysis on_turn to see what action to take')
        if not AMHOT:
            print('broke in app.py like 100 running turn analysis without filling in my turn hand ratings??? ')
        action, extra_information = run_this_on_the_turn_app_dot_py(extra_information, AMHOF, AMHOT,
                                                                    hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                    street_we_are_on)
    elif street_we_are_on == 'on_river':
        print('Running analysis on_river to see what action to take')
        # logger.info('Running analysis on_river to see what action to take')
        # Note signature of run_this_on_the_river_app_dot_py is different from flop and turn, don't go change it.
        action, extra_information = run_this_on_the_river_app_dot_py(extra_information, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                                     AMHOF, AMHOT, AMHOR, my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                                     hand_ratings_board1_summary, hand_ratings_board2_summary, street_we_are_on)
    # print(f'my action on {street_we_are_on} is {action}')
    return action, extra_information


def run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play, street_we_are_on):
    PSABM = PotSizeAndActionBehindMe(my_position)
    chips_detection = cc.detect_chips_in_front_of_players(my_position)
    # N.B. pre_flop there is no pot size, only the total pot amount including bets, just take it as pot size
    pot_size = PSABM.total_bet_amount_under_pot(big_blind)
    if pot_size == 0:
        # MUST GET pot_size right; a lot of things like guy_to_right_bet_size is based on it!!!
        os.system("echo 'pot size could not be detected, folding please look'")
        os.system("say 'pot size could not be detected, folding please look'")
        logger.error(f'#########  WARNING:  pot_size detected as 0 ##########################')
        raise Exception
    total_pot_including_bets = pot_size if not any(chips_detection[plyr_chips] for plyr_chips in chips_detection) else PSABM.total_bet_amount_under_pot(big_blind)

    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    player_plaques = get_plaques(my_position, chips_detection)  # dictionary of player position to their color of plaque
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    guy_to_right_bet_size = pot_size if check_real_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection,
                                                       stack_tracker, {}, {}, no_players_in_pot) else 0
    has_it_been_three_bet = True if check_real_three_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection) else False
    RPF = RunPreFlop(my_position, num_list, suit_list, big_blind, pot_size, guy_to_right_bet_size, has_it_been_three_bet)
    action_pre_flop, extra_information = RPF.pre_flop_action(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)
    if action_pre_flop == 'FOLD':
        pass
    else:
        click_fold_call_bet(action_pre_flop, 100, expected_street='pre_flop_play')  # we don't use second argument in pre_flop (my_SPR_before_any_betting)

    # Available for me to use on future streets:
    # extra_information['i_bet_pre_flop']
    # extra_information['opp_bet_pre_flop']
    # extra_information['limped_pre_flop']

    return action_pre_flop, extra_information


def check_real_raise(my_position, player_plaques, total_pot_including_bets, pot_size,
                     guy_to_right_bet_size, has_it_been_three_bet):
    """This function will cover the edgeish case where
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
    *****

    e.g. pot is 7.2, I bet 7.2, opp raises all in with 10;
    bet_amount is calculated to be 10, which is <= 2*pot_size


    Bot_run issues:
    on river, first to act bets 1.2 into pot of 9, I call because it is a fake bet.
    It is a three way pot and alst to act raises to 14.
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
        # in has_it_been_three_bet calculation I do check pot sizes to make sure it is a real 3-bet!
        return True
    number_of_bettors = sum(player_plaques[pos] == 'orange' for pos in player_plaques)
    if number_of_bettors >= 2:
        return True
    # if I bet 1 SPR and opp raises to 1.8SPR (they are all in for example or even if not)
    number_of_callers_in_pot = sum(player_plaques[pos] in ('green', 'pink', 'orange') for pos in player_plaques)
    number_of_callers_in_pot = number_of_callers_in_pot - 1 if number_of_callers_in_pot >= 2 else number_of_callers_in_pot

    if not number_of_callers_in_pot:
        if player_plaques[my_position] == 'orange':
            number_of_callers_in_pot = 1

    # EDGE CASE! - if it is back to me to act and I was one of the callers;
    # remove me as a caller to calculate real/correct bet_amount - this is defo correct, don't change it.
    if player_plaques[my_position] == 'green':
        number_of_callers_in_pot -= 1

    bet_amount = (total_pot_including_bets - pot_size) - (number_of_callers_in_pot * pot_size)

    if number_of_bettors >= 2:
        # See bottom of function comment; expect if two bettors
        # (i.e. a likely raisor for bet_amount to be larger)
        # So expectation is that bet_amount should be quite big if it is a real raise!
        if bet_amount <= 1.8 * pot_size:
            return False
        else:
            print(f'I called or bet, and a small raise was detected so I am treating it as a call'
                  f'and calling it myself, bet_amount calculated is {bet_amount}')
            logger.info(f'I called or bet, and a small raise was detected so I am treating it as a call'
                        f'and calling it myself, bet_amount calculated is {bet_amount}')
            return True

    if bet_amount <= 1.8 * pot_size:
        print(f'I called or bet, and a small raise was detected so I am treating it as a call'
              f'and calling it myself, bet_amount calculated is {bet_amount}')
        logger.info(f'I called or bet, and a small raise was detected so I am treating it as a call'
                    f'and calling it myself, bet_amount calculated is {bet_amount}')
        return False

    return True


def calling_tiny_raise(my_SPR_before_any_betting, guy_to_right_bet_size, street_we_are_on,
                       SPR_of_table_not_including_me, player_plaques, extra_information):
    click_fold_call_bet('CALL', my_SPR_before_any_betting, check_raise_conditions_met=False,
                                guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                                SPR_of_table_not_including_me=SPR_of_table_not_including_me)
    if player_plaques[my_position] == 'green':
        extra_information['opp_bet_on_flop'] = True
        return 'CALL', extra_information
    elif player_plaques[my_position] == 'orange':
        # Small raise is dangerous by opp, so set it so that they BET on flop
        extra_information['opp_bet_on_flop'] = True
        return 'BET', extra_information
    else:
        os.system("echo 'unexpected path reached, check app dot pie'")
        os.system("say 'unexpected path reached, check app dot pie'")
        return 'FOLD', extra_information


def run_this_on_the_flop_app_dot_py(extra_information, AMHOF,
                                    hand_ratings_board1_summary, hand_ratings_board2_summary,
                                    street_we_are_on):

    PSABM = PotSizeAndActionBehindMe(my_position)
    chips_detection = cc.detect_chips_in_front_of_players(my_position)
    player_plaques = get_plaques(my_position, chips_detection)  # dictionary of player position to their color of plaque
    pot_size = PSABM.pot_size(big_blind)
    if pot_size == 0:
        # MUST GET pot_size right; a lot of things like guy_to_right_bet_size is based on it!!!
        os.system("echo 'pot size could not be detected, setting it to three point two ON THE FLOP, please look'")
        os.system("say 'pot size could not be detected, setting it to three point two ON THE FLOP, please look'")
        logger.error(f'#########  WARNING:  pot_size detected as 0 ##########################')
        logger.error(f'#########  WARNING:  Setting it to 3.2 ON THE FLOP ##########################')
        if not any(chips_detection[chips] for chips in chips_detection):
            # Only set it if no one bet.
            pot_size = 3.2
        else:
            os.system("echo 'pot size could not be detected, folding hand and moving to next hand'")
            os.system("say 'pot size could not be detected, folding hand and moving to next hand'")
            raise Exception
    if pot_size > big_blind * 100 * 6:
        os.system("echo 'pot size detected as a huge number, folding please look'")
        os.system("say 'pot size detected as a huge number, folding please look'")
        # THIS IS AN ISSUE!!! BECAUSE SPR OF EVERYONE WILL BE SET TO 0.000001 and I go all in in these
        # cases with something weak.
        raise Exception
    total_pot_including_bets = pot_size if not any(chips_detection[plyr_chips] for plyr_chips in chips_detection) else PSABM.total_bet_amount_under_pot(big_blind)
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    has_it_been_three_bet = True if check_real_three_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection, no_players_in_pot) else False
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    guy_to_right_bet_size = pot_size if check_real_bet(player_plaques, pot_size, total_pot_including_bets,chips_detection, stack_tracker,
                                                       hand_ratings_board1_summary, hand_ratings_board2_summary, no_players_in_pot) or has_it_been_three_bet else 0
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques, no_players_in_pot, fold_tracker, guy_to_right_bet_size, my_position=my_position)
    my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker, has_it_been_three_bet,
                                                                                         pot_size, total_pot_including_bets,
                                                                                         player_plaques, guy_to_right_bet_size, fold_tracker,
                                                                                         my_position=my_position)

    if player_plaques[my_position] in ('green', 'orange'):
        real_raise = check_real_raise(my_position, player_plaques, total_pot_including_bets, pot_size,
                                      guy_to_right_bet_size, has_it_been_three_bet)
        if not real_raise:
            return calling_tiny_raise(my_SPR_before_any_betting, guy_to_right_bet_size, street_we_are_on,
                                      SPR_of_table_not_including_me, player_plaques, extra_information)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, player_plaques)

    AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)

    action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                            my_SPR, my_SPR_before_any_betting, extra_information,
                                                                            has_it_been_three_bet, SPR_of_table_not_including_me, my_position, player_plaques,
                                                                            no_players_in_pot, pot_size, total_pot_including_bets,
                                                                            am_i_in_position_to_bettor)
    # Consider check-raise condition
    check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                           pot_size, my_SPR, my_SPR_before_any_betting, stack_tracker, guy_to_right_bet_size,
                                                           'flop', check_raise_hand_condition, SPR_of_table_not_including_me,
                                                            big_blind, no_players_in_pot)

    # Say something if we are 3-betting!
    # if action_on_flop == 'BET' and guy_to_right_bet_size:
    #     os.system("echo 'Raising a BET please look!'")
    #     os.system("say 'Raising a BET please look'")
    #
    # if action_on_flop == 'CALL' and has_it_been_three_bet:
    #     os.system("echo 'Calling a three bet, please look'")
    #     os.system("say 'Calling a three bet, please look'")

    if action_on_flop == 'FOLD':
        pass
    else:
        click_fold_call_bet(action_on_flop, my_SPR_before_any_betting, check_raise_conditions_met=check_raise_conditions,
                            guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                            SPR_of_table_not_including_me=SPR_of_table_not_including_me, player_plaques=player_plaques)
    extra_information['my_on_flop_action'] = action_on_flop
    extra_information['i_bet_on_flop'] = True if action_on_flop == 'BET' else False
    extra_information['opp_bet_on_flop'] = True if (guy_to_right_bet_size and action_on_flop == 'CALL') else False
    extra_information['checked_on_flop'] = True if (not guy_to_right_bet_size and action_on_flop == 'CALL') else False
    logger.info(f'\npot_size = {pot_size} '
                f'\ntotal_pot_including_bets = {total_pot_including_bets} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nplayer_plaques = {player_plaques} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nchips_detection = {chips_detection} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR = {my_SPR} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nstack_tracker = {stack_tracker} '
                f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_flop = {action_on_flop}')
    return action_on_flop, extra_information


def run_this_on_the_turn_app_dot_py(extra_information, AMHOF, AMHOT,
                                    hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                    street_we_are_on):

    PSABM = PotSizeAndActionBehindMe(my_position)
    chips_detection = cc.detect_chips_in_front_of_players(my_position)
    player_plaques = get_plaques(my_position, chips_detection)  # dictionary of player position to their color of plaque
    pot_size = PSABM.pot_size(big_blind)
    if pot_size == 0:
        # MUST GET pot_size right; a lot of things like guy_to_right_bet_size is based on it!!!
        os.system("echo 'pot size could not be detected, setting it to three point two ON THE TURN please look'")
        os.system("say 'pot size could not be detected, setting it to three point two ON THE TURN please look'")
        logger.error(f'#########  WARNING:  pot_size detected as 0 ##########################')
        logger.error(f'#########  WARNING:  Setting it to 3.2 ON THE FLOP ##########################')
        if not any(chips_detection[chips] for chips in chips_detection):
            # Only set it if no one bet.
            pot_size = 3.2
        else:
            os.system("echo 'pot size could not be detected, folding hand and moving to next hand'")
            os.system("say 'pot size could not be detected, folding hand and moving to next hand'")
            raise Exception
    if pot_size > big_blind * 100 * 6:
        os.system("echo 'pot size detected as a huge number, folding please look'")
        os.system("say 'pot size detected as a huge number, folding please look'")
        # THIS IS AN ISSUE!!! BECAUSE SPR OF EVERYONE WILL BE SET TO 0.000001 and I go all in in these
        # cases with something weak.
        raise Exception
    total_pot_including_bets = pot_size if not any(chips_detection[plyr_chips] for plyr_chips in chips_detection) else PSABM.total_bet_amount_under_pot(big_blind)
    has_it_been_three_bet = True if check_real_three_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection) else False
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    guy_to_right_bet_size = pot_size if check_real_bet(player_plaques, pot_size, total_pot_including_bets,chips_detection, stack_tracker,
                                                       hand_ratings_turn1_summary, hand_ratings_turn2_summary, no_players_in_pot) or has_it_been_three_bet else 0
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques, no_players_in_pot, fold_tracker, guy_to_right_bet_size, my_position=my_position)
    my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker, has_it_been_three_bet,
                                                                                         pot_size, total_pot_including_bets,
                                                                                         player_plaques, guy_to_right_bet_size, fold_tracker,
                                                                                         my_position=my_position)
    if player_plaques[my_position] in ('green', 'orange'):
        real_raise = check_real_raise(my_position, player_plaques, total_pot_including_bets, pot_size,
                                      guy_to_right_bet_size, has_it_been_three_bet)
        if not real_raise:
            return calling_tiny_raise(my_SPR_before_any_betting, guy_to_right_bet_size, street_we_are_on,
                                      SPR_of_table_not_including_me, player_plaques, extra_information)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, player_plaques)
    ATD = AnalyseTurnDecision(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind)
    action_on_turn, check_raise_hand_condition = ATD.analyse_action_on_turn(hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                                            extra_information, AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting,
                                                                            no_players_to_act_ahead_of_me, guy_to_right_bet_size,
                                                                            has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                            SPR_of_table_not_including_me)

    # Add check raise check here
    check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                           pot_size, my_SPR, my_SPR_before_any_betting, stack_tracker, guy_to_right_bet_size,
                                                            'turn', check_raise_hand_condition, SPR_of_table_not_including_me,
                                                            big_blind, no_players_in_pot)

    # Might be worth leavign the below in just to get my attention- but tell mum
    # if action_on_turn == 'BET' and guy_to_right_bet_size:
    #     os.system("echo 'Raising a BET please look!'")
    #     os.system("say 'Raising a BET please look'")
    # if action_on_turn == 'CALL' and has_it_been_three_bet:
    #     os.system("echo 'Calling a three bet, please look'")
    #     os.system("say 'Calling a three bet, please look'")

    # bot_run75_scenario1 - read the function comments
    # If I was aggressor on previous street and SPR on this stree is <= 1
    # And I have ANYTHING rated -> BET
    higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
    if extra_information.get('i_bet_on_flop'):
        if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
            if any(hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary) or any(hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary):
                action_on_turn = 'BET'

    if action_on_turn == 'FOLD':
        pass
    else:
        click_fold_call_bet(action_on_turn, my_SPR_before_any_betting, check_raise_conditions_met=check_raise_conditions,
                            guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                            SPR_of_table_not_including_me=SPR_of_table_not_including_me, player_plaques=player_plaques)
    extra_information['i_bet_on_turn'] = True if action_on_turn == 'BET' else False
    extra_information['opp_bet_on_turn'] = True if guy_to_right_bet_size else False
    extra_information['checked_on_turn'] = True if not guy_to_right_bet_size and action_on_turn == 'CALL' else False
    logger.info(f'\npot_size = {pot_size} '
                f'\ntotal_pot_including_bets = {total_pot_including_bets} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nplayer_plaques = {player_plaques} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR = {my_SPR} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nstack_tracker = {stack_tracker} '
                f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_turn = {action_on_turn}')
    return action_on_turn, extra_information


def run_this_on_the_river_app_dot_py(extra_information, river1, river2, AMHOF, AMHOT, AMHOR,
                                     my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                     hand_ratings_river1_summary, hand_ratings_river2_summary,
                                     street_we_are_on):

    PSABM = PotSizeAndActionBehindMe(my_position)
    chips_detection = cc.detect_chips_in_front_of_players(my_position)
    player_plaques = get_plaques(my_position, chips_detection)  # dictionary of player position to their color of plaque
    pot_size = PSABM.pot_size(big_blind)
    if pot_size == 0:
        # MUST GET pot_size right; a lot of things like guy_to_right_bet_size is based on it!!!
        os.system("echo 'pot size could not be detected, folding please look'")
        os.system("say 'pot size could not be detected, folding please look'")
        logger.error(f'#########  WARNING:  pot_size detected as 0 ##########################')
        raise Exception
    if pot_size > big_blind * 100 * 6:
        os.system("echo 'pot size detected as a huge number, folding please look'")
        os.system("say 'pot size detected as a huge number, folding please look'")
        # THIS IS AN ISSUE!!! BECAUSE SPR OF EVERYONE WILL BE SET TO 0.000001 and I go all in in these
        # cases with something weak.
        raise Exception
    total_pot_including_bets = pot_size if not any(chips_detection[plyr_chips] for plyr_chips in chips_detection) else PSABM.total_bet_amount_under_pot(big_blind)
    has_it_been_three_bet = True if check_real_three_bet(player_plaques, pot_size, total_pot_including_bets, chips_detection) else False
    fold_tracker = plip.detect_if_cards_in_hand(my_position)
    stack_tracker = get_stack_sizes(my_position, fold_tracker, pot_size)
    no_players_in_pot = sum(not val for val in fold_tracker.values())
    guy_to_right_bet_size = pot_size if check_real_bet(player_plaques, pot_size, total_pot_including_bets,chips_detection, stack_tracker,
                                                       hand_ratings_river1_summary, hand_ratings_river2_summary, no_players_in_pot) or has_it_been_three_bet else 0
    am_i_in_position_to_bettor = am_i_in_position_to_bettor_calculator(player_plaques, no_players_in_pot, fold_tracker, guy_to_right_bet_size, my_position=my_position)
    my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me = my_SPR_calculator(stack_tracker, has_it_been_three_bet,
                                                                                         pot_size, total_pot_including_bets,
                                                                                         player_plaques, guy_to_right_bet_size, fold_tracker,
                                                                                         my_position=my_position)

    if player_plaques[my_position] in ('green', 'orange'):
        real_raise = check_real_raise(my_position, player_plaques, total_pot_including_bets, pot_size,
                                      guy_to_right_bet_size, has_it_been_three_bet)
        if not real_raise:
            return calling_tiny_raise(my_SPR_before_any_betting, guy_to_right_bet_size, street_we_are_on,
                                      SPR_of_table_not_including_me, player_plaques, extra_information)

    no_players_to_act_ahead_of_me = calculate_no_players_to_act(fold_tracker, my_position, player_plaques)
    ARD = AnalyseRiverDecision(guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2,
                               AMHOF, AMHOT, AMHOR)

    # exploiting inside the analyse function because my hand rating is computed in there
    action_on_river, check_raise_hand_condition = ARD.analyse_my_hand_against_river(fold_tracker, my_position,
                                                        guy_to_right_bet_size, extra_information,
                                                        AMHOF, AMHOT, AMHOR,
                                                        no_players_to_act_ahead_of_me,
                                                        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                        hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                        has_it_been_three_bet, no_players_in_pot,
                                                        my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                                        am_i_in_position_to_bettor)

    # Might be worth leavign the below in just to get my attention- but tell mum
    # if action_on_river == 'BET' and guy_to_right_bet_size:
    #     os.system("echo 'Raising a BET please look!'")
    #     os.system("say 'Raising a BET please look'")
    # if action_on_river == 'CALL' and has_it_been_three_bet:
    #     os.system("echo 'Calling a three bet, please look'")
    #     os.system("say 'Calling a three bet, please look'")

    # Add check raise check here
    check_raise_conditions = are_check_raise_conditions_met(fold_tracker, no_players_to_act_ahead_of_me,
                                                            pot_size, my_SPR, my_SPR_before_any_betting, stack_tracker, guy_to_right_bet_size,
                                           'river', check_raise_hand_condition, SPR_of_table_not_including_me,
                                                            big_blind, no_players_in_pot)

    if action_on_river == 'FOLD':
        pass
    else:
        click_fold_call_bet(action_on_river, my_SPR_before_any_betting, check_raise_conditions_met=check_raise_conditions,
                            guy_to_right_bet_size=guy_to_right_bet_size, expected_street=street_we_are_on,
                            SPR_of_table_not_including_me=SPR_of_table_not_including_me, player_plaques=player_plaques)
    extra_information['my_on_river_action'] = action_on_river
    logger.info(f'\npot_size = {pot_size} '
                f'\ntotal_pot_including_bets = {total_pot_including_bets} '
                f'\nguy_to_right_bet_size = {guy_to_right_bet_size} '
                f'\nhas_it_been_three_bet = {has_it_been_three_bet} '
                f'\nplayer_plaques = {player_plaques} '
                f'\nfold_tracker = {fold_tracker} '
                f'\nno_players_to_act_ahead_of_me = {no_players_to_act_ahead_of_me} '
                f'\nno_players_in_pot = {no_players_in_pot} '
                f'\nmy_SPR = {my_SPR} '
                f'\nmy_SPR_before_any_betting = {my_SPR_before_any_betting} '
                f'\nstack_tracker = {stack_tracker} '
                f'\nSPR_of_table_not_including_me ={SPR_of_table_not_including_me} '
                f'\nam_i_in_position_to_bettor ={am_i_in_position_to_bettor} '
                f'\nextra_information = {extra_information}'
                f'\n # action_on_river = {action_on_river}')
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
    to fill this in. So it doesn't need to be my turn to act to run this!
    """
    street_we_are_on = ftr.determine_on_what_street()
    streets_completed[street_we_are_on] = True
    # logger.info(f'# Filling hand_rating on street {street_we_are_on}')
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
        logger.info(f'flop1, flop2 = {flop1}, {flop2}')
        if not misdetected_board:
            AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
            my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
            my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,\
            hand_ratings_board1_summary, hand_ratings_board2_summary = AMHOF.my_hand_ratings_on_both_flops(extra_information)
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = flop1, flop2

    elif street_we_are_on == 'on_turn':
        TT = TheTurn()
        turn1, turn2, misdetected_board = TT.organise_turn()
        logger.info(f'turn1, turn2 = {turn1}, {turn2}')
        if not misdetected_board:
            AMHOT = FillMyHandOnTurn(num_list, suit_list, turn1, turn2, extra_information, AMHOF)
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
            (my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
             hand_ratings_board1_summary, hand_ratings_board2_summary) = AMHOR.my_hand_ratings_on_both_rivers()

    return my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
           hand_ratings_board1_summary, hand_ratings_board2_summary, \
           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on, streets_completed, misdetected_board, \
           AMHOF, AMHOT, AMHOR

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
    return False

def check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
    latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])
    if street_to_num_mapper[street_we_are_on] < latest_street:
        print('previous_street_detected')
        logger.info('previous_street_detected')
        return True
    return False


def analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                           my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                           hand_ratings_board1_summary, hand_ratings_board2_summary,
                           flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                           street_to_num_mapper, AMHOF, AMHOT, AMHOR):
    """
    N.B. if previous_street is detected or pre_flop_edge_case has been hit, you don't wan to
    fold your current hand, instead you want to just return and run your bot from the start again!
    """
    if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
        return 'FOLD', {}, 'previous_street_detected'
    while streets_completed[street_we_are_on]:
        # We only break out of this for loop when a NEW street is detected;
        # whether it is a street ahead, or a street behind (new hand entirely)
        if check_my_turn_to_act.is_it_my_turn_to_act():
            street_we_are_on = ftr.determine_on_what_street()
            if street_we_are_on == 'pre_flop_play' and check_pre_flop_edge_case():
                print(f'pre_flop_edge_case hit, moving to new hand')
                logger.info(f'pre_flop_edge_case hit, moving to new hand')
                return 'FOLD', {}, 'pre_flop_edge_case_hit'
            # if it is my turn to act, it means I acted and someone bet or raised ahead of me, so it is my turn again.
            action, extra_information = go_to_the_right_street(action, street_we_are_on, extra_information,
                                                               my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
                                                               hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                               flop_turn_river_cards_board_1, flop_turn_river_cards_board_2,
                                                               AMHOF, AMHOT, AMHOR)
            if action == 'FOLD':
                return 'FOLD', extra_information, False
            street_we_are_on = ftr.determine_on_what_street()
            if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
                return 'FOLD', {}, 'previous_street_detected'

        street_we_are_on = ftr.determine_on_what_street()
        if not streets_completed[street_we_are_on]:
            # Next street detected
            print(f'Next street detected, streets_completed looks like: {streets_completed}')
            logger.info(f'Next street detected, streets_completed looks like: {streets_completed}')
            return action, extra_information, False

        street_we_are_on = ftr.determine_on_what_street()
        if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
            return 'FOLD', {}, 'previous_street_detected'

    # Don't believe I need the below return, but my bot broke with
    #       File "/Users/patrickchong/Desktop/poker_bot_final/app.py", line 502, in run_new_hand
    #     action, extra_information, end_hand_reason = analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
    # TypeError: cannot unpack non-iterable NoneType object
    # looking on the web what causes this is if nothing is returned
    return action, extra_information, False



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
                 street_to_num_mapper = {'first_run': -1, 'pre_flop_play': 0, 'on_flop': 1, 'on_turn': 2, 'on_river': 3}):

    # Our hand should be live here
    while True:
        # For each hand, we are inside this while loop
        action = None
        street_we_are_on = ftr.determine_on_what_street()
        latest_street = max(street_to_num_mapper[street] for street in streets_completed if streets_completed[street])

        # We jump into this while statement once 99we have filled in out current hand (in fill_my_hand... it marks the current street as True),
        # and we stay in this while statement until we are in a different street.
        # We do this because if it is our turn to act twice but in the same street, then we don't need to run fill_my_hand... again,
        # only need to run analyse_my_hand...
        while streets_completed[street_we_are_on]:
            # Check that fill_my_hand... has been run on current street.
            if any([(street_we_are_on == 'on_flop' and not AMHOF) or (street_we_are_on == 'on_turn' and not AMHOT) or (street_we_are_on == 'on_river' and not AMHOR)]):
                logger.info(f'ending_current_hand_we_moved_to_analysis on street: {street_we_are_on} without running fill_my_hand...')
                return f'ending_current_hand_we_moved_to_analysis on street: {street_we_are_on} without running fill_my_hand...'

            # We are on the next street
            street_we_are_on = ftr.determine_on_what_street()
            if street_to_num_mapper[street_we_are_on] > latest_street:
                print('moving on to next street')
                break
            # We are in a previous street than the latest one, so must be next hand -> FOLD
            if check_if_previous_street_detected(street_to_num_mapper, streets_completed, street_we_are_on):
                logger.info(f'end_of_current_hand_previous_street_detected_so_new_hand')
                logger.error(f'latest_street is: {latest_street}, street_to_num_mapper[street_we_are_on] is: {street_to_num_mapper[street_we_are_on]},'
                     f'street_to_num_mapper looks like: {street_to_num_mapper}, streets_completed looks like: {streets_completed}')
                return 'end_of_current_hand_previous_street_detected_so_new_hand'

            # We are on same street, and it is my turn to act again
            if check_my_turn_to_act.is_it_my_turn_to_act() and streets_completed[street_we_are_on] and street_we_are_on == ftr.determine_on_what_street():
                if street_we_are_on == 'pre_flop_play' and check_pre_flop_edge_case():
                    logger.info(f'end_of_current_hand_due_to_pre_flop_edge_case')
                    return 'end_of_current_hand_due_to_pre_flop_edge_case'
                action, extra_information, end_hand_reason = analyse_current_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_made_on_board1,
                                                                                   my_hand_rating_made_on_board2, my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
                                                                                   hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                                                   flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_to_num_mapper,
                                                                                   AMHOF, AMHOT, AMHOR)
                if end_hand_reason:
                    # If previous street detected, you don't want to fold ur current hand,
                    # you just want to re-run bot from start
                    print(f'ending current hand because: {end_hand_reason}')
                    logger.info(f'ending current hand because: {end_hand_reason}')
                    return end_hand_reason

                if action == 'FOLD':
                    logger.info('FOLDING, end_of_current_hand_we_folded_after_analyse_current_street')
                    return 'end_of_current_hand_we_folded_after_analyse_current_street'

        # Fill in strength of my hand on each street
        if not streets_completed[street_we_are_on]:
            (my_hand_rating_made_on_board1, my_hand_rating_made_on_board2,
             my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2,
            hand_ratings_board1_summary, hand_ratings_board2_summary,
            flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, street_we_are_on,
            streets_completed, misdetected_board,
            AMHOF, AMHOT, AMHOR) = fill_my_hand_rating_on_flop_turn_river(streets_completed, extra_information, AMHOF, AMHOT, AMHOR,
                                                                          num_list=num_list, suit_list=suit_list, my_position=my_position)

            print(f'finished filling in my hand rating on street: {street_we_are_on}, waiting for my turn to act.')
            if misdetected_board:
                print('####################  BOARD WAS MISDETECTED, FOLDING CURRENT HAND  ###########################')
                # os.system("echo 'BOARD WAS MISDETECTED, FOLDING CURRENT HAND and moving to next hand'")
                # os.system("say 'BOARD WAS MISDETECTED, FOLDING CURRENT HAND and moving to next hand'")
                print(f'We are on street {ftr.determine_on_what_street()}')
                return 'misdetected_hand_folding_and_moving_to_next_hand'


def generate_print_and_log_static_info():
    # generate static information
    my_position = rfot.take_ss_and_determine_position()
    num_suit_list_generator = generate_num_list_from_my_hand()
    num_list = num_suit_list_generator[0]
    suit_list = num_suit_list_generator[1]

    logger.info(f"\nmy_position = {my_position}"
                f"\nnum_list = {num_list}"
                f"\nsuit_list = {suit_list}"
                f"\nbig_blind = {big_blind}")
    my_pos_in_current_hand = my_position

    return my_position, num_list, suit_list, my_pos_in_current_hand


while True:
    # We only want to ask for big_blind input ONCE
    try:
        big_blind = float(big_blind)
    except:
        big_blind = float(input("Enter what the big blind is: "))

    if check_if_my_cards_are_live():
        print('#################### NOW STARTING A NEW HAND ###############')
        # Start by generating the static information; run all the coordinates scripts
        try:
            my_position, num_list, suit_list, my_pos_in_current_hand = generate_print_and_log_static_info()
        except Exception as err:
            print(f'station info generation raised an exception here is the error: {err}')
            logging.error(f'station info generation raised an exception here is the error: {err}')
            click_fold_call_bet('FOLD', 10)  # Folding current hand to move to next hand
            os.system("echo 'PLEASE RE-START THE BOT, AN ERROR HAS BEEN HIT IN THE CODE'")
            os.system("say 'PLEASE RE-START THE BOT, AN ERROR HAS BEEN HIT IN THE CODE'")
            my_position = 'error_detecting_button'
            # breakpoint()

        # Sometimes, if someone leaves seat button will misdetect
        if my_position == 'error_detecting_button':
            os.system("echo 'Button misdetected, folding hand and moving to next one'")
            os.system("say 'Button misdetected, folding hand and moving to next one'")
            click_fold_call_bet('FOLD', 10)

        if ftr.determine_on_what_street() in ('pre_flop_play', 'on_flop'):  # on_flop in case it is bomb pot
            # Below will keep the bot running even if an Exception is hit
            try:
                return_sth_to_help_unit_testing = run_new_hand(num_list=num_list,
                                                               suit_list=suit_list,
                                                               my_position=my_position,
                                                               streets_completed={'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False, 'first_run': True})  # ENTRY POINT!!!!
                # Just so that I am clicking ONE TIME when FOLDING, click here only
                # If we are here, it means we have broken out of current hand for whatever reason
                click_fold_call_bet('FOLD', 10)

            except Exception as err:
                os.system("echo 'An error has been hit, folding hand and re-starting the bot!!'")
                os.system("say 'An error has been hit, folding hand and re-starting the bot!!'")
                click_fold_call_bet('FOLD', 10)
                logging.exception('Hit an Exception in code, see test2.txt for more details')
                print(f'Exception in code hit, it looks like: {err}')
        else:
            # we started running the bot when it is the turn or river, so we missed any flop or turn detection,
            # FOLD and move to next hand.
            if check_if_my_cards_are_live():
                while not check_my_turn_to_act.is_it_my_turn_to_act():
                    time.sleep(4)
                click_fold_call_bet('FOLD', 10)

    else:
        time.sleep(2)


# print(bot_detection())

# BELOW IS TO HELP TRACK TIMING OF FUNCTIONS
# start_time = time.time()
# end_time = time.time()
# print(f'RPF above and pre_flop_action takes {round(end_time-start_time)}, "seconds")')
