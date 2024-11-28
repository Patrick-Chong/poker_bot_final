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
            return 'BET', True
        # 2 + 2
        if hand_ratings_river1_summary['shared_nuts'] and hand_ratings_river2_summary['shared_nuts']:
            return 'BET', True
        # 2 + 3
        if (hand_ratings_river1_summary['shared_nuts'] and hand_ratings_river2_summary['sth_strong_non_nuts']) or \
                (hand_ratings_river2_summary['shared_nuts'] and hand_ratings_river1_summary['sth_strong_non_nuts']):
            if not self.guy_to_right_bet_size:
                return 'BET', False
            else:
                # CONSIDER folding to 3-bet? - leave it for now, but can add later fold to three bet
                return 'CALL', False

        # 3 + 3
        if hand_ratings_river1_summary['sth_strong_non_nuts'] and hand_ratings_river2_summary['sth_strong_non_nuts']:
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # CAN ADD CALL HERE ONCE YOU HAVE ADDED 3-BET DETECTION,
                    # HERE DEFINITELY WANT TO FOLD TO ANY 3-BETS.
                    return 'FOLD', False

        # check/fold - I don't have a strong enough hand
        if not self.guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False

