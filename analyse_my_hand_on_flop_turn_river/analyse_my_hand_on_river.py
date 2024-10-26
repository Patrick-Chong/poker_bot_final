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
                                      my_hand_rating_made_on_board1, my_hand_rating_made_on_board2):
        """
        Absolute coconuts is like nut flush, NOT nut straight. Anything where pot cannot be split. (unless nut straight on both boards and nothing copleted on both)
        - did_i_river_flush_on_river: 'nut' / 'some'
        - did_i_river_quads_or_house_on_river : 'trips' / 'some_house' / 'over_house' / 'under_house' / 'nut_house' / 'quads'
        - did_i_river_straight_on_river : 'nut_straight' / 'some_straight'
        - did_i_river_set_on_river : 'top' / 'middle' / 'bottom'
        """
        has_it_been_three_bet = True if self.guy_to_right_bet_size > self.pot_size else False

        # First fill in flush_made_on_turn_second_or_third_nut_flush and non_nut_straight_made_on_turn_noth_changed_on_river
        # I didn't have access to what i hit on the turn in fill_my_hands_on_river, but I have access to it here

        hand_ratings_river1['non_shared_nuts']['nut_flush'] = True if self.did_i_river_flush_on_river1 == 'nut' else False
        hand_ratings_river1['non_shared_nuts']['overhouse'] = True if self.did_i_river_quads_or_house_on_river1 == 'over_house' else False
        hand_ratings_river1['non_shared_nuts']['quads'] = True if self.did_i_river_quads_or_house_on_river1 == 'quads' else False
        hand_ratings_river1['non_shared_nuts']['nut_house'] = True if self.did_i_river_quads_or_house_on_river1 == 'nut_house' else False
        hand_ratings_river1['non_shared_nuts']['straight_flush'] = True if self.did_i_river_straight_flush_river1 else False
        hand_ratings_river1['non_shared_nuts']['non_shared_house'] = True if self.rivered_nut_house_non_shared_river1 else False

        hand_ratings_river1['shared_nuts']['nut_straight'] = True if self.did_i_river_straight_on_river1 == 'nut_straight' else False

        hand_ratings_river1['sth_strong_non_nuts']['any_set_nothing_complete'] = True if self.did_i_river_set_nothing_complete_river1 else False
        hand_ratings_river1['sth_strong_non_nuts']['flush_made_on_turn_second_or_third_nut_flush'] = False  # add it in river analysis
        hand_ratings_river1['sth_strong_non_nuts']['top_two_pair_nothing_complete'] = self.did_i_river_top_two_pair_nothing_complete_river1
        hand_ratings_river1['sth_strong_non_nuts']['some_house'] = True if self.did_i_river_quads_or_house_on_river1 == 'some_house' else False
        hand_ratings_river1['sth_strong_non_nuts']['trips'] = True if self.did_i_river_quads_or_house_on_river1 == 'trips' else False
        hand_ratings_river1['sth_strong_non_nuts']['non_nut_straight_made_on_turn_noth_changed_on_river'] = False  # add it in river analysis
        # opp bets on turn and I called
        hand_ratings_river1['sth_strong_non_nuts']['some_flush_made_on_river'] = True if self.did_i_river_flush_on_river2 else False
        hand_ratings_river1['sth_strong_non_nuts']['non_nut_straight_made_on_river_no_straights_avail_on_turn'] = True if self.did_i_river_straight_on_river1 == 'some_straight' else False
        hand_ratings_river1['sth_strong_non_nuts']['any_house_made_on_river_flush_or_straight_made_on_turn'] = True if (self.did_i_river_quads_or_house_on_river1 and self.did_i_river_quads_or_house_on_river1 != 'trips') else False




        if not any([hand for hand in what_I_hit_on_river_for_logger_only]):
            print('I hit nothing on river')
            logger.info('I hit nothing on river')
        else:
            for hand in what_I_hit_on_river_for_logger_only:
                if what_I_hit_on_river_for_logger_only[hand]:
                    print(f'I hit the following on the river: {hand} with value: {what_I_hit_on_river_for_logger_only[hand]}')
                    logger.info(f'I hit the following on the river: {hand} with value: {what_I_hit_on_river_for_logger_only[hand]}')

        # Cases where I have absolute nuts (ie. not shared nuts) on one board - of course BET
        # rivered nut flush - coconuts
        if not self.did_board_pair_on_river1:
            if self.did_i_river_flush_on_river1 == 'nut':
                print(f'BETTING on river I hit nut flush')
                logger.info(f'BETTING on river I hit nut flush')
                return 'BET'
        if not self.did_board_pair_on_river2:
            if self.did_i_river_flush_on_river2 == 'nut':
                print(f'BETTING on river I hit nut flush')
                logger.info(f'BETTING on river I hit nut flush')
                return 'BET'

        # Rivered straight flush on one board
        if self.did_i_river_straight_flush_river1 or self.did_i_river_straight_flush_river2:
            print(f'BETTING on river I hit straight flush on one board')
            logger.info(f'BETTING on river I hit straight flush on one board')
            return 'BET'

        # rivered quads or overhouse (not sure overhouse, leave for now) - coconuts
        if self.did_i_river_quads_or_house_on_river1 in ('quads', 'over_house'):
            print(f'BETTING on river I hit overhouse or quads')
            logger.info(f'BETTING on river I hit overhouse or quads')
            return 'BET'
        if self.did_i_river_quads_or_house_on_river2 in ('quads', 'over_house'):
            print(f'BETTING on river I hit overhouse or quads')
            logger.info(f'BETTING on river I hit overhouse or quads')
            return 'BET'

        # rivered top set, no flush, board pair or made straight on board - coconuts
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1:
            if self.did_i_river_set_on_river1 == 'top':
                print(f'BETTING on river I hit top set nothing completed')
                logger.info(f'BETTING on river I hit top set nothing completed')
                return 'BET'
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2:
            if self.did_i_river_set_on_river2 == 'top':
                print(f'BETTING on river I hit top set nothing completed')
                logger.info(f'BETING on river I hit top set nothing completed')
                return 'BET'

        # Nut straight on one or both boards
        nut_straight_no_flush_no_paired_board_river1 = None
        nut_straight_no_flush_no_paired_board_river2 = None
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1:
            if self.did_i_river_straight_on_river1 == 'nut_straight':
                nut_straight_no_flush_no_paired_board_river1 = True
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2:
            if self.did_i_river_straight_on_river2 == 'nut_straight':
                nut_straight_no_flush_no_paired_board_river2 = True
        # nut straight + nut straight - i.e. absolute nuts
        if nut_straight_no_flush_no_paired_board_river1 and nut_straight_no_flush_no_paired_board_river2:
            print(f'BETTING on river I hit nut straight both boards')
            logger.info(f'BETTING on river I hit nut straight both boards')
            return 'BET'


        # Special case, where it was checked around on the turn or I was aggressor on the turn
        # And I have position on the river and it is checked to me again
        # And I have something decent -> BET
        # Consider adding the below, it is very helpful in many situations, leaving it out for now
        # if extra_information['i_bet_on_turn'] or extra_information['checked_on_turn']:
        #     if no_players_to_act_ahead_of_me == 0:

        # MULTI - WAY
        # any nut straight, and it has not been 3-bet, call it from any position
        if self.did_i_river_straight_on_river1 == 'nut_straight' or self.did_i_river_straight_on_river2 == 'nut_straight':
            if not has_it_been_three_bet:
                print(f'CALLING, I hit nut straight on one board and it was not three bet before me')
                logger.info(f'CALLING, I hit nut straight on one board and it was not three bet before me')
                return 'CALL'

        # flush flush (call if at most 'bet' before me and no one else to act ahead of me)
        if self.did_i_river_flush_on_river1 == 'some' and self.did_i_river_flush_on_river2 == 'some':
            # TO DO: Add here some logic: either the flushes completed on the river.
            # OR it I was bettor on the turn or it was checked around on the turn

            if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                print(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
                logger.info(f'BETTING, I am last to act and it was checked to me and I have flushes on both boards')
                return 'BET'

            if not has_it_been_three_bet:
                print(f'CALLING, I hit flushes on both boards and no one three-bet')
                logger.info(f'CALLING, I hit flushes on both boards and no one three-bet')
                return 'CALL'

        # any set with no made flush, straight, pair board; and it has not been 3-bet, call it from any position
        if not self.did_board_pair_on_river1 and not self.did_flush_completed_on_river1 and not self.did_straight_complete_on_river1:
            if self.did_i_river_set_on_river1:
                if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    return 'BET'
                elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
                    print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    return 'CALL'
        if not self.did_board_pair_on_river2 and not self.did_flush_completed_on_river2 and not self.did_straight_complete_on_river2:
            if self.did_i_river_set_on_river2:
                if not no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    print(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    logger.info(f'BETTING, checked to me on river and I am last to act with a set and nothing completed')
                    return 'BET'
                elif not no_players_to_act_ahead_of_me == 0 and guy_to_right_bet_size and not has_it_been_three_bet:
                    print(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    logger.info(f'CALLING, someone bet, I am last to act, it was not three bet, and I have set with nothing completed')
                    return 'CALL'

        # check/fold - I don't have a strong enough hand
        if not self.guy_to_right_bet_size:
            return 'CALL'
        else:
            return 'FOLD'
