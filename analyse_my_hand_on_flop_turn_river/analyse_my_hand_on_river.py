from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver

from collections import Counter
import logging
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
        self.guy_to_right_bet_size = guy_to_right_bet_size

    def analyse_my_hand_against_river(self, fold_tracker, my_position, guy_to_right_bet_size, extra_information,
                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                      hand_ratings_river1, hand_ratings_river2,
                                      hand_ratings_river1_summary, hand_ratings_river2_summary):

        has_it_been_three_bet = True if self.guy_to_right_bet_size > self.pot_size else False

        # N.B. at the end of fill_my_hand_on_river I print what the summaries ratings of both rivers are
        # so no need to do it here, it should be clear what I hit, if anything.

        # First fill in flush_made_on_turn_second_or_third_nut_flush and non_nut_straight_made_on_turn_noth_changed_on_river
        # I didn't have access to what I hit on the turn in fill_my_hands_on_river, but I have access to it here
        hand_ratings_river1['sth_strong_non_nuts']['flush_made_on_turn_second_or_third_nut_flush'] = True if AMHOT.turned_second_nut_flush_turn1 else False
        hand_ratings_river2['sth_strong_non_nuts']['flush_made_on_turn_second_or_third_nut_flush'] = True if AMHOT.turned_second_nut_flush_turn2 else False
        hand_ratings_river1['sth_strong_non_nuts']['non_nut_straight_made_on_turn_noth_changed_on_river'] = True if AMHOT.turned_some_straight_turn1 else False
        hand_ratings_river2['sth_strong_non_nuts']['non_nut_straight_made_on_turn_noth_changed_on_river'] = True if AMHOT.turned_some_straight_turn2 else False

        # Update the summary for the above 4 items
        hand_ratings_river1_summary['sth_strong_non_nuts'] = True if \
            any([hand_ratings_river1[combi][combi2] for combi in hand_ratings_river1 for combi2 in hand_ratings_river1['sth_strong_non_nuts']]) else False
        hand_ratings_river2_summary['sth_strong_non_nuts'] = True if \
            any([hand_ratings_river2[combi][combi2] for combi in hand_ratings_river2 for combi2 in hand_ratings_river2['sth_strong_non_nuts']]) else False

        # 1 + 1
        if hand_ratings_river1_summary['non_shared_nuts'] or hand_ratings_river2_summary['non_shared_nuts']:
            return 'BET'
        # 2 + 2
        if hand_ratings_river1_summary['shared_nuts'] and hand_ratings_river2_summary['shared_nuts']:
            return 'BET'
        # 2 + 3
        if (hand_ratings_river1_summary['shared_nuts'] and hand_ratings_river2_summary['sth_strong_non_nuts']) or \
                (hand_ratings_river2_summary['shared_nuts'] and hand_ratings_river1_summary['sth_strong_non_nuts']):
            if not self.guy_to_right_bet_size:
                return 'BET'
            else:
                # CONSIDER folding to 3-bet?
                return 'CALL'

        # 3 + 3
        if hand_ratings_river1_summary['sth_strong_non_nuts'] and hand_ratings_river2_summary['sth_strong_non_nuts']:
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    return 'BET'
                else:
                    # CAN ADD CALL HERE ONCE YOU HAVE ADDED 3-BET DETECTION,
                    # HERE DEFINITELY WANT TO FOLD TO ANY 3-BETS.
                    return 'FOLD'

        # check/fold - I don't have a strong enough hand
        if not self.guy_to_right_bet_size:
            return 'CALL'
        else:
            return 'FOLD'


        # Special case, where it was checked around on the turn or I was aggressor on the turn
        # And I have position on the river and it is checked to me again
        # And I have something decent -> BET
        # Consider adding the below, it is very helpful in many situations, leaving it out for now
        # if extra_information['i_bet_on_turn'] or extra_information['checked_on_turn']:
        #     if no_players_to_act_ahead_of_me == 0:

        # # MULTI - WAY
        # # any nut straight, and it has not been 3-bet, call it from any position
        # if self.did_i_river_straight_on_river1 == 'nut_straight' or self.did_i_river_straight_on_river2 == 'nut_straight':
        #     if not has_it_been_three_bet:
        #         print(f'CALLING, I hit nut straight on one board and it was not three bet before me')
        #         logger.info(f'CALLING, I hit nut straight on one board and it was not three bet before me')
        #         return 'CALL'
        #
        # # flush flush (call if at most 'bet' before me and no one else to act ahead of me)
        # if self.did_i_river_flush_on_river1 == 'some' and self.did_i_river_flush_on_river2 == 'some':
        #     # TO DO: Add here some logic: either the flushes completed on the river.
        #     # OR it I was bettor on the turn or it was checked around on the turn
        #
        #     if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
        #         print(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
        #         logger.info(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
        #         return 'BET'
        #
        #     if not has_it_been_three_bet:
        #         print(f'CALLING, I hit flushes on both boards and no one three-bet')
        #         logger.info(f'CALLING, I hit flushes on both boards and no one three-bet')
        #         return 'CALL'
        #
        # # any set with no made flush, straight, pair board; and it has not been 3-bet, call it from any position
        # if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1:
        #     if self.did_i_river_set_on_river1:
        #         if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
        #             print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
        #             logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
        #             return 'BET'
        #         elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
        #             print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
        #             logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
        #             return 'CALL'
        # if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2:
        #     if self.did_i_river_set_on_river2:
        #         if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
        #             print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
        #             logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
        #             return 'BET'
        #         elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
        #             print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
        #             logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
        #             return 'CALL'


