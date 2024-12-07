from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver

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
                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                      has_it_been_three_bet, no_players_in_pot):
        """
        1) Non-shared nuts
            - nut flush
            - overhouse
            - quads
            - straight flush
            - non-shared house (other paired card is on other board) - and it is top card paired
        2) Shared nuts:
            - nut straight
            - nut house

        Splitting out sth_strong_non_nuts into sth_strong_non_nuts_nothing_completed and sth_strong_non_nuts
        because then I can pair the latter with shared_nuts for example. Otherwise if things have completed
        like a flush, then I don't know what happens if someone raises it.

        3) sth_strong_non_nuts_no_turn_aggro (depends on whether I was aggressor on turn or someone else):
            # no bet on turn or I bet:
                - any set nothing complete
                - flush made on turn and I have second or third nut flush
                - top two pair with nothing completed
                - two pair with top pair nothing completed
                - any house, or trips (made on turn on river)
                - straight completed on turn and I have any straight

        3.5) sth_strong_non_nuts_aggro_on_turn
            # someone bet on turn and I called
                - flush made on river, and I have some flush
                - non-nut straight made on river, no straight available on turn
                - any house made on river (with flush or straight completed on turn)
        """
        # N.B. at the end of fill_my_hand_on_river I print what the summaries ratings of both rivers are
        # so no need to do it here, it should be clear when logging what I hit, if anything.

        # First fill in flush_made_on_turn_second_or_third_nut_flush and non_nut_straight_made_on_turn_noth_changed_on_river
        # I didn't have access to what I hit on the turn in fill_my_hands_on_river, but I have access to it here
        hand_ratings_river1['sth_strong_non_nuts'] = dict()
        hand_ratings_river2['sth_strong_non_nuts'] = dict()
        hand_ratings_river1['sth_strong_non_nuts_no_turn_aggro']['flush_made_on_turn_second_or_third_nut_flush'] = True if AMHOT.turned_second_nut_flush_turn1 else False
        hand_ratings_river2['sth_strong_non_nuts_no_turn_aggro']['flush_made_on_turn_second_or_third_nut_flush'] = True if AMHOT.turned_second_nut_flush_turn2 else False
        hand_ratings_river1['sth_strong_non_nuts_no_turn_aggro']['non_nut_straight_made_on_turn_noth_changed_on_river'] = True if AMHOT.turned_some_straight_turn1 else False
        hand_ratings_river2['sth_strong_non_nuts_no_turn_aggro']['non_nut_straight_made_on_turn_noth_changed_on_river'] = True if AMHOT.turned_some_straight_turn2 else False

        # Update the hand_ratings_river_summary with the above 4 items
        # (the above 4 couldn't be filled in fill_my_hand_on_river because we don't
        # have access to AMHOT there)
        hand_ratings_river1_summary['sth_strong_non_nuts'] = True if any([card for card in hand_ratings_river1['sth_strong_non_nuts'].values()]) else False
        hand_ratings_river2_summary['sth_strong_non_nuts'] = True if any([card for card in hand_ratings_river2['sth_strong_non_nuts'].values()]) else False

        # non-shared nuts on one river
        if hand_ratings_river1_summary.get('non_shared_nuts') or hand_ratings_river2_summary.get('non_shared_nuts'):
            # want to consider if I have overhouse and opp has quads?
            return 'BET', True
        # shared nuts on both rivers
        if hand_ratings_river1_summary.get('shared_nuts') and hand_ratings_river2_summary.get('shared_nuts'):
            return 'BET', True

        # # sth_strong_non_nuts, this is dependent on turn play too
        # if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):


        # if (hand_ratings_river1_summary.get('shared_nuts') and hand_ratings_river2_summary.get('sth_strong_non_nuts')) or \
        #         (hand_ratings_river2_summary.get('shared_nuts') and hand_ratings_river1_summary.get('sth_strong_non_nuts')):
        #     if not self.guy_to_right_bet_size:
        #         return 'BET', False
        #     else:
        #         # CONSIDER folding to 3-bet? - DONE
        #         if has_it_been_three_bet:
        #             return 'FOLD', False
        #         else:
        #             return 'CALL', False
        #
        # # sth_strong_non_nuts on both rivers
        # if hand_ratings_river1_summary.get('sth_strong_non_nuts') and hand_ratings_river2_summary.get('sth_strong_non_nuts'):
        #     # I am last to act and checked to me
        #     if no_players_to_act_ahead_of_me == 0:
        #         if not self.guy_to_right_bet_size:
        #             return 'BET', False
        #         else:
        #             # FOLD TO THREE BET - DONE
        #             if has_it_been_three_bet:
        #                 return 'FOLD', False
        #             else:
        #                 return 'CALL', False
        #
        #     if no_players_in_pot <= 3:
        #         if extra_information['i_bet_on_turn'] or extra_information['checked_on_turn']:
        #             if not guy_to_right_bet_size:
        #                 return 'BET', False
        #
        # # check/fold - I don't have a strong enough hand
        # if not self.guy_to_right_bet_size:
        #     return 'CALL', False
        # else:
        #     return 'FOLD', False

