from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver

from collections import Counter
import logging

from test_suite.test_analyse_my_hand_on_flop_turn_river.test_fill_my_hand_on_river import guy_to_right_bet_size

logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


class AnalyseRiverDecision(FillMyHandOnRiver):

    def __init__(self, guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2):
        FillMyHandOnRiver.__init__(self, num_list, suit_list, river1, river2)
        self.num_list = num_list
        self.suit_list = suit_list
        self.pot_size = pot_size
    def board_paired_on_river_play(self, AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                   guy_to_right_bet_size, extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                   higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting):
        # Overhouse - don't go all in unless something strong on other river too OR I have nut overhouse, so only losing to quads.
        # N.B. Because there could be another overhouse bigger than mine!
        # breakpoint()
        if AMHOR.did_i_river_quads_or_house_on_river1 == 'overhouse' or AMHOR.did_i_river_quads_or_house_on_river2 == 'overhouse':
            overhouse_scenario_hit, action_on_river, three_bet = self.overhouse_on_river_play(AMHOR, AMHOT,
                                                                                              hand_ratings_river1_summary,
                                                                                              hand_ratings_river2_summary,
                                                                                              guy_to_right_bet_size,
                                                                                              extra_information,
                                                                                              has_it_been_three_bet,
                                                                                              higest_SPR_of_other_players_in_pot,
                                                                                              my_SPR_before_any_betting)
            return overhouse_scenario_hit, action_on_river, three_bet

        # If I make some house on the river that was not there on turn, and I am IP, checked to me -> BET
        if (AMHOR.did_i_river_quads_or_house_on_river1 and not AMHOT.did_board_pair_on_turn1) or \
                (AMHOR.did_i_river_quads_or_house_on_river2 and not AMHOT.did_board_pair_on_turn2):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # else:
                # Whether I call depends on what kind of house I have and what is on the other board!
                # if not has_it_been_three_bet:
                #     if AMHOR.did_i_river_quads_or_house_on_river1


        return False, 'blank', 'blank'


    def overhouse_on_river_play(self, AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                guy_to_right_bet_size, extra_information, has_it_been_three_bet,
                                higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting):
        # if we are in here, I have overhouse on at least one of the rivers
        if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
            return True, 'BET', False

        if AMHOR.did_i_river_quads_or_house_on_river1 == 'overhouse':
            if any(hand_ratings_river2_summary.get(rating) for rating in hand_ratings_river2_summary):
                return True, 'BET', True
            elif self.num_list.count(self.river1_nums[0]) >= 2:
                # If I have the biggest overhouse in case more than one available
                return True, 'BET', True
            else:
                # bot_run41_scenario1
                if not guy_to_right_bet_size:
                    if extra_information.get('opp_bet_on_turn'):
                        if not AMHOT.did_board_pair_on_turn1:
                            return True, 'BET', False
                # bot_run28_scenario2_rivered_overhouse_checked_on_turn
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
        if AMHOR.did_i_river_quads_or_house_on_river2 == 'overhouse':
            if any(hand_ratings_river1_summary.get(rating) for rating in hand_ratings_river1_summary):
                return True, 'BET', True
            elif self.num_list.count(self.river2_nums[0]) >= 2:
                return True, 'BET', True
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('opp_bet_on_turn'):
                        if not AMHOT.did_board_pair_on_turn2:
                            return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        return False, 'blank', 'blank'


    def analyse_my_hand_against_river(self, fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                      hand_ratings_river1, hand_ratings_river2,
                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                      has_it_been_three_bet, no_players_in_pot,
                                      my_SPR, my_SPR_before_any_betting, SPR_of_table_not_including_me):
        """
        1) Non-shared nuts
            - nut flush
            - overhouse (removed, condifered separately)
            - quads
            - straight flush
            - non-shared house (other paired card is on other board) - and it is top card paired
            - top set nothing completed

        2) Shared nuts:
            - nut straight
            - nut house

        4) sth_strong_nothing_completed_on_river
            - any set nothing complete
            - top two pair with nothing completed
            - two pair with top pair nothing completed

        5) sth_strong_completed_on_river
            - flush made on river, and I have some flush
            - non-nut straight made on river, no straight available on turn
            - any house made on river (with flush or straight completed on turn)

        6) ratings_based_on_made_turn
        Although not rated I have some scenarios where I hit something on the turn, where the turn completed
        like a straight completed or flush completed and I don't have the nut straight or nut flush but have
        some flush or straight and it was e.g. checked around on turn, then I know chances are my made hand is good.
        """
        # breakpoint()
        # higest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
        # As opp's SPR could be < 1, not just my SPR.
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

        # bot_run41_scenario1 straight completed on turn, board paired on river and I hit some house
        # was bet into me on turn, and checked to me on river
        if AMHOR.did_board_pair_on_river1 or AMHOR.did_board_pair_on_river2:
            board_paired_scenario_hit, action_on_river, three_bet = self.board_paired_on_river_play(AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                                                                    guy_to_right_bet_size, extra_information, has_it_been_three_bet,
                                                                                                    no_players_to_act_ahead_of_me, higest_SPR_of_other_players_in_pot,
                                                                                                    my_SPR_before_any_betting)
            if board_paired_scenario_hit:
                return action_on_river, three_bet

        # non-shared nuts on one river
        if hand_ratings_river1_summary.get('non_shared_nuts') or hand_ratings_river2_summary.get('non_shared_nuts'):
            return 'BET', True

        # shared nuts on one board and SPR <= 1 on river
        if hand_ratings_river1_summary.get('shared_nuts') or hand_ratings_river2_summary.get('shared_nuts'):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                # SPR too shallow to do anything but get it in
                return 'BET', False

        # shared nuts on both rivers
        if hand_ratings_river1_summary.get('shared_nuts') and hand_ratings_river2_summary.get('shared_nuts'):
            return 'BET', True
        # breakpoint()
        # I have shared nuts on one river and something decent on the other
        if hand_ratings_river1_summary.get('shared_nuts') and (
                hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river') or
                hand_ratings_river2_summary.get('sth_strong_completed_on_river')):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            # I am IP
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # it has been 3-bet
                        if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                            return 'CALL', False  # there's a chance I am getting 3/4ed
            # I am OOP
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('checked_on_turn'):
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # it has been 3-bet
                        if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                            return 'CALL', False  # there's a good chance I am getting 3/4ed,
                                                  # but off that opp would check on turn
                        else:
                            return 'FOLD', False
        # Exactly the same as above but with rivers swapped around
        if hand_ratings_river2_summary.get('shared_nuts') and (
                hand_ratings_river1_summary.get('sth_strong_nothing_completed_on_river') or
                hand_ratings_river1_summary.get('sth_strong_completed_on_river')):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            # I am IP
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # it has been 3-bet
                        if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                            return 'CALL', False  # there's a good chance I am getting 3/4ed
            # I am OOP
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('checked_on_turn') or extra_information.get('i_bet_on_turn'):
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # it has been 3-bet
                        if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                            return 'CALL', False  # there's a good chance I am getting 3/4ed, but off that opp would check on turn
                        else:
                            return 'FOLD', False

        # Below are considerations where I HIT SOMETHING DECENT MADE ON TURN
        turned_something_made_turn1 = True if any([AMHOT.turned_second_nut_flush_turn1,
                                                   AMHOT.turned_second_nut_house_turn1, AMHOT.turned_weak_house_turn1,
                                                   AMHOT.turned_underhouse_turn1, AMHOT.turned_trips_turn1,
                                                   AMHOT.turned_some_straight_turn1]) else False
        turned_something_made_turn2 = True if any([AMHOT.turned_second_nut_flush_turn2,
                                                   AMHOT.turned_second_nut_house_turn2, AMHOT.turned_weak_house_turn2,
                                                   AMHOT.turned_underhouse_turn2, AMHOT.turned_trips_turn2,
                                                   AMHOT.turned_some_straight_turn2]) else False

        # bot_run40 if I have set on a straight made board on turn, and it is checked all around
        # Add this set to turned_something_made_turn above, as it is decent, and likely good
        if extra_information.get('checked_on_turn'):
            if AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1:
                turned_something_made_turn1 = True
            if AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2:
                turned_something_made_turn2 = True

        # breakpoint()
        # I hit shared nuts on one river, and something made on turn
        if ((hand_ratings_river1_summary.get('shared_nuts') and turned_something_made_turn2) or
                (hand_ratings_river2_summary.get('shared_nuts') and turned_something_made_turn1)):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False

            if extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:  # Consider folding but if I hit something made on turn
                        return 'CALL', False       # and it was checked, then I am likely good.


            if guy_to_right_bet_size and not has_it_been_three_bet:  # Consider checking if I am IP to bettor, I don't want to
                return 'CALL', False                                 # face a check-raise if someone behind me bet

        # From running bot - if I hit any house/trips on BOTH RIVERS, at least call if not bet myself!
        if any([hand_ratings_river1['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] or
                hand_ratings_river1['sth_strong_nothing_completed_on_river']['top_two_pair_nothing_complete'] or
                hand_ratings_river1['sth_strong_completed_on_river']['trips'] or
                hand_ratings_river1['sth_strong_completed_on_river']['some_house']]) and \
            any([hand_ratings_river2['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] or
                hand_ratings_river2['sth_strong_nothing_completed_on_river']['top_two_pair_nothing_complete'] or
                hand_ratings_river2['sth_strong_completed_on_river']['trips'] or
                hand_ratings_river2['sth_strong_completed_on_river']['some_house']]):
            # TO CONSIDER LATER: add extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn')
            # ADD too if more than one person called, then lean towards folding if I have trips
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # See bot_run28 scenario3 checked on turn and I hit nut house on river with overhouse avail, IP
        if hand_ratings_river2['sth_strong_completed_on_river'].get('nut_house_with_overhouse_avail') or \
                hand_ratings_river1['sth_strong_completed_on_river'].get('nut_house_with_overhouse_avail'):
            if extra_information.get('checked_on_turn'):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                else:
                    if no_players_to_act_ahead_of_me <= 1:
                        return 'BET', False


        # bot_run40, if I river straight on river that wasn't there on turn,
        # TODO: should add that nothing changed on other board -> BET
        if extra_information.get('checked_on_turn'):
            if (not AMHOT.did_straight_complete_on_turn1 and hand_ratings_river1_summary.get('non_shared_nuts')) or \
                    (not AMHOT.did_straight_complete_on_turn2 and hand_ratings_river2_summary.get('non_shared_nuts')):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False


        # bot_run40_scenario4 straight completed on river checked through, nothing changed on that straight board, and was BET
        # See bot_run test function description, but we won't call if there is an Ace on the river
        if (AMHOT.did_straight_complete_on_turn1 and AMHOR.did_straight_complete_on_river1 and AMHOR.did_i_river_straight_on_river1 and 14 not in AMHOR.river1_nums) or \
                (AMHOT.did_straight_complete_on_turn2 and AMHOR.did_straight_complete_on_river2 and AMHOR.did_i_river_straight_on_river2 and 14 not in AMHOR.river2_nums):
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me <= 1:
                    return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run42_scenario2
        # I hit some straight on the turn IP, Opp check called, nothing changed on this board, but on other one something complete
        # Opp checked to me again -> BET
        if AMHOT.did_straight_complete_on_turn1 and AMHOT.turned_some_straight_turn1 and not AMHOR.did_board_pair_on_river1 and not AMHOR.did_i_river_flush_on_river1 and (AMHOT.nothing_completed_turn2 or AMHOT.did_straight_complete_on_turn2) or \
                AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_some_straight_turn2 and not AMHOR.did_board_pair_on_river2 and not AMHOR.did_i_river_flush_on_river2 (AMHOT.nothing_completed_turn1 or AMHOT.did_straight_complete_on_turn1):
            if no_players_in_pot <= 3:
                if no_players_to_act_ahead_of_me == 0:
                    if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            # I want to fold, unless I have hit something on other board? But then again should call because I am likely good on on non-nutted straight river
                            return 'CALL', False
                # given low SPR, I would call as long as my straight is still there on the turn where I turned a non-nutted straight,
                return 'CALL', False

        # bot_run47_scenario2 nut straight on turn became some straight on the river, I am in position or low SPR -> BET
        # if I have something decent on other board then BET even if SPR is not low
        # breakpoint()
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1 == 'some_straight' and (AMHOR.did_i_river_straight_on_river2 == 'some_straight' or AMHOR.did_i_river_set_on_river2)) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2 == 'some_straight' and (AMHOR.did_i_river_straight_on_river1 == 'some_straight' or AMHOR.did_i_river_set_on_river1)):
            if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
                return 'BET', False
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me == 0:
                    return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False


        # TODO: one big consideration is if nuts change don the river and you are hu or even not and it is checked to you
        # this is a high risk pay but worth it in a lot of situations, just writing here as a reminder

        # check/fold - I don't have a strong enough hand
        if not guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False
