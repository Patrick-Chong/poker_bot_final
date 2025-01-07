import pytest
import mock
from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision


my_position = 6
num_list = [14, 13, 12, 10, 9, 8]
suit_list = ['S', 'S', 'D', 'D', 'H', 'H']
big_blind = 1
guy_to_right_bet_size = 0
pot_size = 0
my_SPR = 10
my_SPR_before_any_betting= 10
my_hand_rating_made_on_flop1 = dict()
my_hand_rating_made_on_flop2 = dict()
my_hand_rating_draw_on_flop1 = dict()
my_hand_rating_draw_on_flop2 = dict()
hand_ratings_flop1_summary = {'made_hand_wont_change': False}
hand_ratings_flop2_summary = {'made_hand_wont_change': False}
extra_information = dict()
no_players_to_act_ahead_of_me = 0
hit_anything_hand_ratings_flop1 = False
hit_anything_hand_ratings_flop2 = False
has_it_been_three_bet = False
SPR_of_table = {}
player_plaques = {}
no_players_in_pot = 5
total_pot_including_bets = pot_size

class TestAnalyseFlopDecision:
    @pytest.mark.parametrize('guy_to_right_bet_size,pot_size,expected', [
        (0, 5, False),
        (5, 6, False),
        (11, 3, True),
    ])
    def test_has_it_been_three_bet_or_more(self, guy_to_right_bet_size, pot_size, expected):
        with mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            afd.pot_size = pot_size
            afd.guy_to_right_bet_size = guy_to_right_bet_size
            actual = afd.has_it_been_three_bet_or_more()
            assert actual == expected

    @pytest.mark.parametrize('flopped_top_set_no_made_flush_straight_flop1,'
                             'flopped_top_set_no_made_flush_straight_flop2,'
                             'hand_ratings_flop1_summary,hand_ratings_flop2_summary,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'nothing_completed_flop1,nothing_completed_flop2,'
                             'expected', [
        # I have top set nothing complete on flop1 and flop2
        (True, True, {}, {}, 0, 0, True, True, ('BET',True)),
        # top set on flop1 + one of (1 / 1.5 / 2 / 3.5 / 4) on flop2; something made that is
        (True, False, {}, {'made_hand_unlikely_to_change': True}, 0, 0, True, True, ('BET', True)),
        (False, True, {'made_hand_unlikely_to_change': True}, {}, 0, 0, True, True, ('BET', True)),  # top set on flop2 + one of (1 / 1.5 / 2 / 3.5 / 4) in flop1; something made that is
        # # top set flop1 + weak draw flop2 + nobody bet
        (True, False, {}, {'weak_draw': True}, 0, 0, True, True, ('BET', False)),
        (True, False, {}, {'weak_draw': True}, 0, 88, True, True, ('CALL', False)),  # top set flop1 + weak draw flop2 + someone bet
        (False, True, {'weak_draw': True}, {}, 0, 0, True, True, ('BET', False)),  # top set flop2 + weak draw flop1 + someone bet
        (False, True, {'weak_draw': True}, {}, 0, 88, True, True, ('CALL', False)),  # top set flop2 + weak draw flop1 + someone bet
        # top set flop1 + nothing complete flop2, I am IP and no on e bet
        (True, False, {}, {}, 0, 0, True, True, ('BET', False)),
        (True, False, {}, {}, 0, 88, True, True, ('CALL', False)),# top set flop1 + nothing complete flop2, I am IP but someone bet
        (True, False, {}, {}, 1, 0, True, True, ('BET', False)),  # top set flop1 + nothing complete flop2, I am IP and no one bet
        (False, True, {}, {}, 0, 0, True, True, ('BET', False)),  # top set flop2 + nothing complete flop1, I am IP and no one bet
        (False, True, {}, {}, 0, 88, True, True, ('CALL', False)),  # top set flop2 + nothing complete flop1, I am IP but someone bet
        (False, True, {}, {}, 1, 0, True, True, ('BET', False)),  # top set flop2 + nothing complete flop1, I am IP and no one bet
    ])
    def test_flopped_top_set_no_made_straight_or_flush(self, flopped_top_set_no_made_flush_straight_flop1,
                                                       flopped_top_set_no_made_flush_straight_flop2,
                                                       hand_ratings_flop1_summary,hand_ratings_flop2_summary,
                                                       no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                                                       nothing_completed_flop1,nothing_completed_flop2,
                                                       expected):
        """
        N.B. I'll test each portion of the function according to the sections of the comments in the function.
        """
        with ((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                            return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOF = mock.Mock()
            AMHOF.flopped_top_set_no_made_flush_straight_flop1 = flopped_top_set_no_made_flush_straight_flop1
            AMHOF.flopped_top_set_no_made_flush_straight_flop2 =flopped_top_set_no_made_flush_straight_flop2
            no_players_to_act_ahead_of_me =no_players_to_act_ahead_of_me

            actual = afd.flopped_top_set_no_made_straight_or_flush(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                   my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                   hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                   AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                   my_SPR, my_SPR_before_any_betting, has_it_been_three_bet)
            assert actual == expected

    @pytest.mark.parametrize('flopped_underhouse_flop1,flopped_trips_flop1,flopped_house_with_overhouse_avail_flop1,'
                             'flopped_underhouse_flop2,flopped_trips_flop2,flopped_house_with_overhouse_avail_flop2,'
                             'hand_ratings_flop1_summary,hand_ratings_flop2_summary,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'nothing_completed_flop1,nothing_completed_flop2,'
                             'hit_anything_hand_ratings_flop1,hit_anything_hand_ratings_flop2,'
                             'my_SPR,my_SPR_before_any_betting,has_it_been_three_bet,expected', [
                                 # I am IP, flopped one of underhouse/trips/nut house with overhouse avail flop1 + nothing_completed_flop2
                                 (True, False, False, False, False, False,  {}, {}, 0, 0, False, True, False, False, 5, 100, False, ('BET', False)),
                                 (True, False, False, False, False, False,  {}, {}, 0, 0, False, False, False, True, 5, 100, False, ('BET', False)),  # same as above but with + hit_anything_hand_ratings_flop2
                                 (False, False, False, True, False, False,  {}, {}, 0, 0, True, False, False, False, 5, 100, False, ('BET', False)),  # I am IP, flopped one of underhouse/trips/nut house with overhouse avail flop2 + nothing_completed_flop2
                                 (False, False, False, True, False, False,  {}, {}, 0, 0, False, False, True, False, 5, 100, False, ('BET', False)),   # I am IP, flopped one of underhouse/trips/nut house with overhouse avail flop2 + hit_anything_hand_ratings_flop2
                                 # same as above but guy_to_right_bet  - check my written notes, this scenario doesn't make sense

                                 # if there are others to act ahead of me
                                 # I have one of underhouse/trips/house_with_overhouse flop1 and something rated on flop2 + someone bet
                                 (True, False, False, False, False, False, {}, {'made_hand_unlikely_to_change':True},
                                    2, 10, False, True, False, False, 4, 100, False, ('CALL', False)),
                                # I have one of underhouse/trips/house_with_overhouse flop1 and something rated on flop2 +  no one
                                (True, False, False, False, False, False, {}, {'made_hand_unlikely_to_change': True},
                                 2, 0, False, True, False, False, 4, 100, False, ('BET', False)),
                                # Same as above two but the other flops
                                (False, False, False, True, False, False, {'made_hand_unlikely_to_change': True}, {},
                                 2, 10, False, True, False, False, 4, 100, False, ('CALL', False)),
                                (False, False, False, True, False, False, {'made_hand_unlikely_to_change': True}, {},
                                 2, 0, False, True, False, False, 4, 100, False, ('BET', False)),

                                 # TO BE ADDED LATER IN CODE:
                                # exploit at the bottom of the function
                                 # SPR is between 1 and 4, I am last to act and no one BET
                                # (False, False, False, False, False, False, {'made_hand_unlikely_to_change': True}, {},
                                #  0, 0, False, True, False, False, 4, 100, False, ('BET', False)),
                                # exploit - but check fold as someone bet
                                # (False, False, False, False, False, False, {'made_hand_unlikely_to_change': True}, {},
                                #  0, 10, False, True, False, False, 4, 100, False, ('FOLD', False)),
                                # # exploit - but check fold as people ahead of me to act
                                # (False, False, False, False, False, False, {'made_hand_unlikely_to_change': True}, {},
                                #  2, 0, False, True, False, False, 4, 100, False, ('CALL', False)),
                             ])
    def test_board_paired_on_flop(self, flopped_underhouse_flop1,flopped_trips_flop1,flopped_house_with_overhouse_avail_flop1,
                                  flopped_underhouse_flop2,flopped_trips_flop2,flopped_house_with_overhouse_avail_flop2,
                                  hand_ratings_flop1_summary,hand_ratings_flop2_summary,
                                  no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                                  nothing_completed_flop1,nothing_completed_flop2,
                                  hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2,
                                  my_SPR, my_SPR_before_any_betting, has_it_been_three_bet, expected):
        with ((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit', return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOF = mock.Mock()
            AMHOF.flopped_underhouse_flop1 = flopped_underhouse_flop1
            AMHOF.flopped_underhouse_flop2 = flopped_underhouse_flop2
            AMHOF.flopped_trips_flop1 = flopped_trips_flop1
            AMHOF.flopped_trips_flop2 = flopped_trips_flop2
            AMHOF.flopped_house_with_overhouse_avail_flop1 = flopped_house_with_overhouse_avail_flop1
            AMHOF.flopped_house_with_overhouse_avail_flop2 = flopped_house_with_overhouse_avail_flop2
            AMHOF.nothing_completed_flop1 = nothing_completed_flop1
            AMHOF.nothing_completed_flop2 = nothing_completed_flop2
            AMHOF.hit_anything_hand_ratings_flop1 = hit_anything_hand_ratings_flop1
            AMHOF.hit_anything_hand_ratings_flop2 = hit_anything_hand_ratings_flop2
            actual = afd.board_paired_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                               my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                               hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                               my_SPR, my_SPR_before_any_betting, extra_information, hit_anything_hand_ratings_flop1,
                                               hit_anything_hand_ratings_flop2, has_it_been_three_bet)
            assert actual == expected

    @pytest.mark.parametrize('is_flush_completed_on_flop1,is_flush_completed_on_flop2,'
                             'how_nutted_is_my_flush_flop1,how_nutted_is_my_flush_flop2,'
                             'hand_ratings_flop1_summary,hand_ratings_flop2_summary,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'my_SPR,has_it_been_three_bet,expected', [

                                # exploit,
                                # flush complete flop1 and I have something rated on flop2, no one ahead of me, and checked to me
                                (True, False, False, False, {}, {'made_hand_but_pot_dominated': True}, 0, 0, 5, False, ('BET', False)),
                                # # exploit, flush complete flop2 and I have something rated on flop1, no one ahead of me, and checked to me
                                (False, True, False, False, {'made_hand_but_pot_dominated': True}, {}, 0, 0, 5, False, ('BET', False)),
                                # # As per above but there are players ahead of me
                                (True, False, False, False, {}, {'made_hand_but_pot_dominated': True}, 2, 0, 5, False, ('CALL', False)),

                                # I have second nut flush flop1 and something decent on flop2, no one ahead of me, no one bet
                                (False, False, 'second', False, {}, {'made_hand_unlikely_to_change': True}, 0, 0, 5, False, ('BET', False)),
                                # I have second nut flush flop2 and something decent on flop1, no one ahead of me, no one bet
                                (False, False, False, 'second', {'made_hand_unlikely_to_change': True}, {}, 0, 0, 5, False, ('BET', False)),
                                # I have second nut flush flop1 and something decent on flop2, no one ahead of me, but SOMEONE BET
                                (False, False, 'second', False, {}, {'made_hand_unlikely_to_change': True}, 0, 10, 5, False, ('CALL', False)),
                                # I have second nut flush flop2 and something decent on flop1, no one ahead of me, but SOMEONE BET
                                (False, False, False, 'second', {'made_hand_unlikely_to_change': True}, {}, 0, 10, 5, False, ('CALL', False)),
                                # Comment in the code, below to be added later if players to act ahead
                                # I have second nut flush flop1 and something decent on flop2, players ahead of me, but no one bet
                                (False, False, 'second', False, {}, {'made_hand_unlikely_to_change': True}, 2, 0, 5, False, ('CALL', False)),
                             ])
    def test_flush_completed_on_flop(self, is_flush_completed_on_flop1,is_flush_completed_on_flop2,
                                     how_nutted_is_my_flush_flop1,how_nutted_is_my_flush_flop2,
                                     hand_ratings_flop1_summary,hand_ratings_flop2_summary,
                                     no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                                     my_SPR,has_it_been_three_bet,expected):
        with ((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                            return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOF = mock.Mock()
            AMHOF.is_flush_completed_on_flop1 = is_flush_completed_on_flop1
            AMHOF.is_flush_completed_on_flop2 = is_flush_completed_on_flop2
            AMHOF.how_nutted_is_my_flush_flop1 = how_nutted_is_my_flush_flop1
            AMHOF.how_nutted_is_my_flush_flop2 = how_nutted_is_my_flush_flop2
            actual = afd.flush_completed_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                              my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                              hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                              AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                              my_SPR, extra_information, hit_anything_hand_ratings_flop1,
                                              hit_anything_hand_ratings_flop2, has_it_been_three_bet)
            assert actual == expected

    @pytest.mark.parametrize('nut_house_on_flop1,nut_house_on_flop2,'
                             'nothing_completed_flop1,nothing_completed_flop2,'
                             'hand_ratings_flop1_summary,hand_ratings_flop2_summary,'
                             'hit_anything_hand_ratings_flop1,hit_anything_hand_ratings_flop2,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'my_SPR,expected', [
                                 # Nut house on both flops
                                 (True, True, False, False, {}, {}, False, False, 0, 0, 0, ('BET', True)),
                                 # Nut house on flop1 and something decent flop2, nothing else matters
                                 (True, False, False, False, {}, {'made_hand_unlikely_to_change':True},
                                  False, False, 0, 0, 0, ('BET', True)),
                                 # Nut house on flop2 and something decent flop1, nothing else matters
                                 (False, True, False, False, {'made_hand_unlikely_to_change': True}, {},
                                  False, False, 0, 0, 0, ('BET', True)),
                                 # Nut house on flop1 and weak draw flop2, no one ahead of me, checked to me
                                 (True, False, False, False, {}, {'weak_draw': True},
                                  False, False, 0, 0, 0, ('BET', False)),
                                 # Nut house on flop1 and weak draw flop2, no one ahead of me, BET AHEAD OF ME
                                 (True, False, False, False, {}, {'weak_draw': True},
                                  False, False, 0, 10, 0, ('CALL', False)),
                                # Nut house on flop1 and weak draw flop2, people to act ahead of me
                                (True, False, False, False, {}, {'weak_draw': True},
                                 False, False, 2, 0, 0, ('CALL', False)),

                                # Nut house on flop1 and nothing rated other flop2 and nothing completed on flop2, no one bet, I'm last to act
                                (True, False, False, True, {}, {},
                                 False, False, 0, 0, 0, ('BET', False)),
                                # Same as above, flop1 nut house but someone bet
                                (True, False, False, True, {}, {},
                                 False, False, 0, 10, 0, ('CALL', False)),
                                # Same as above, flop1 nut house but players ahead of me
                                (True, False, False, True, {}, {},
                                 False, False, 2, 0, 0, ('CALL', False)),

                                # Same as above, flop1 nut house but something completed on flop2 but I have nothing rated,
                                # no one ahead of me, and no one bet
                                (True, False, False, False, {}, {},
                                 False, False, 0, 0, 0, ('BET', False)),
                                # Same as above but someone bet
                                (True, False, False, False, {}, {},
                                 False, False, 0, 10, 0, ('CALL', False)),
                                # Same as above but I am not last to act
                                (True, False, False, False, {}, {},
                                 False, False, 2, 0, 0, ('CALL', False)),

                                # The following 6 tests are the same as last 6 tests above but flip the flops around
                                # Nut house on flop2 and nothing rated other flop1 and nothing completed on flop1, no one bet, I'm last to act
                                (False, True, True, False, {}, {},
                                 False, False, 0, 0, 0, ('BET', False)),
                                # Same as above, flop2 nut house but someone bet
                                (False, True, True, True, {}, {},
                                 False, False, 0, 10, 0, ('CALL', False)),
                                # Same as above, flop2 nut house but players ahead of me
                                (False, True, True, False, {}, {},
                                 False, False, 2, 0, 0, ('CALL', False)),
                                #
                                (False, True, False, False, {}, {},
                                 False, False, 0, 0, 0, ('BET', False)),
                                # Same as above but someone bet
                                (False, True, False, False, {}, {},
                                 False, False, 0, 10, 0, ('CALL', False)),
                                # Same as above but I am not last to act
                                (False, True, False, False, {}, {},
                                 False, False, 2, 0, 0, ('CALL', False)),
                             ])
    def test_flopped_nut_house(self, nut_house_on_flop1,nut_house_on_flop2,
                                     nothing_completed_flop1,nothing_completed_flop2,
                                     hand_ratings_flop1_summary,hand_ratings_flop2_summary,
                                     hit_anything_hand_ratings_flop1,hit_anything_hand_ratings_flop2,
                                     no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                                     my_SPR,expected):
        with ((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                            return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOF = mock.Mock()
            AMHOF.nut_house_on_flop1 = nut_house_on_flop1
            AMHOF.nut_house_on_flop2 = nut_house_on_flop2
            AMHOF.nothing_completed_flop1 = nothing_completed_flop1
            AMHOF.nothing_completed_flop2 = nothing_completed_flop2
            AMHOF.hand_ratings_flop1_summary = hand_ratings_flop1_summary
            AMHOF.hand_ratings_flop2_summary = hand_ratings_flop2_summary
            AMHOF.hit_anything_hand_ratings_flop1 = hit_anything_hand_ratings_flop1
            AMHOF.hit_anything_hand_ratings_flop2 = hit_anything_hand_ratings_flop2
            actual = afd.flopped_nut_house(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                 my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                 hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                 AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                 my_SPR, extra_information, hit_anything_hand_ratings_flop1,
                                                 hit_anything_hand_ratings_flop2)
            assert actual == expected

    @pytest.mark.parametrize('nut_house_on_flop1,nut_house_on_flop2,'
                             'hand_ratings_flop1_summary,hand_ratings_flop2_summary,'
                             'nothing_completed_flop1,nothing_completed_flop2,'
                             'hit_anything_hand_ratings_flop1,hit_anything_hand_ratings_flop2,'
                             'no_players_to_act_ahead_of_me,guy_to_right_bet_size,'
                             'expected', [
                                 # I have nut house on both boards
                                 (True, True, {}, {}, False, False, False, False, 0, 0, ('BET', True)),
                                 # nuts house flop1 and something made flop2
                                 (True, False, {}, {'made_hand_unlikely_to_change': True}, False, False, False, False,  0, 0, ('BET', True)),
                                # nuts house flop2 and something made flop1
                                (False, True, {'made_hand_unlikely_to_change': True}, {}, False, False, False, False,  0, 0, ('BET', True)),
                                # nut house flop1 and weak draw flop2, I am last to act and checked to me
                                (True, False, {}, {'weak_draw': True}, False, False, False, False,  0, 0, ('BET', False)),
                                # same as above but someone bet into me
                                (True, False, {}, {'weak_draw': True}, False, False, False, False,  0, 7, ('CALL', False)),

                                # nut house flop1, did not hit anything on flop2 and flop2 not completed, I'm last to act and no one bet
                                (True, False, {}, {}, False, True, False, False, 0, 0, ('BET', False)),
                                # same as above but someone bet
                                (True, False, {}, {}, False, True, False, False, 0, 10, ('CALL', False)),
                                # same as above but players ahead of me to act
                                (True, False, {}, {}, False, True, False, False, 3, 10, ('CALL', False)),
                                # same as above but something is completed on flop2, checked to me and I'm last to act
                                (True, False, {}, {}, False, False, False, False, 0, 0, ('BET', False)),
                                # same as above but something is completed on flop2, and someone bet
                                (True, False, {}, {}, False, False, False, False, 0, 10, ('FOLD', False)),

                                # exact same as directly above but with flop1 and flop2 swapped
                                (False, True, {}, {}, True, False, False, False, 0, 0, ('BET', False)),
                                (False, True, {}, {}, True, False, False, False, 0, 10, ('CALL', False)),
                                (False, True, {}, {}, True, False, False, False, 3, 10, ('CALL', False)),
                                (False, True, {}, {}, False, False, False, False, 0, 0, ('BET', False)),
                                (False, True, {}, {}, False, False, False, False, 0, 10, ('FOLD', False)),

                             ])
    def test_flopped_nut_house(self, nut_house_on_flop1,nut_house_on_flop2,
                               hand_ratings_flop1_summary,hand_ratings_flop2_summary,
                               nothing_completed_flop1,nothing_completed_flop2,
                               hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2,
                               no_players_to_act_ahead_of_me,guy_to_right_bet_size,
                               expected):
        with ((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                            return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']])))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)
            AMHOF = mock.Mock()
            AMHOF.nut_house_on_flop1 = nut_house_on_flop1
            AMHOF.nut_house_on_flop2 = nut_house_on_flop2
            AMHOF.hand_ratings_flop1_summary = hand_ratings_flop1_summary
            AMHOF.hand_ratings_flop2_summary = hand_ratings_flop2_summary
            AMHOF.nothing_completed_flop1 = nothing_completed_flop1
            AMHOF.nothing_completed_flop2 = nothing_completed_flop2

            actual = afd.flopped_nut_house(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                           my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                           hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                           AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                           my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2,
                                           has_it_been_three_bet)
            assert actual == expected

    @pytest.mark.parametrize(
        'my_hand_rating_made_on_flop1,my_hand_rating_made_on_flop2,'
        'guy_to_right_bet_size,expected_res', [
            # made_hand_wont_changed hit on flop1
            ({'made_hand_wont_change':True}, {}, 5, ('BET', True)),
            # made_hand_wont_changed hit on flop2
            ({}, {'made_hand_wont_change': True}, 5, ('BET', True)),

            # 1 on flop1 + anything (except 3) flop2
            ({'made_hand_unlikely_to_change': True}, {'made_nuts_but_vulnerable': True}, 5, ('BET', True)),
            ({'made_hand_unlikely_to_change': True}, {'made_hand_but_pot_dominated': True}, 5, ('BET', True)),
            ({'made_hand_unlikely_to_change': True}, {'monster_draw': True}, 5, ('BET', True)),
            # 1 on flop2 + anything (except 3) flop1
            ({'made_nuts_but_vulnerable': True}, {'made_hand_unlikely_to_change': True}, 5, ('BET', True)),
            ({'made_hand_but_pot_dominated': True}, {'made_hand_unlikely_to_change': True}, 5, ('BET', True)),
            ({'monster_draw': True}, {'made_hand_unlikely_to_change': True}, 5, ('BET', True)),

            # made_hand_unlikely_to_change + weak draw, someone bet and no one bet
            ({'made_hand_unlikely_to_change': True}, {'weak_draw': True}, 5, ('CALL', False)),
            ({'weak_draw': True}, {'made_hand_unlikely_to_change': True}, 5, ('CALL', False)),
            ({'made_hand_unlikely_to_change': True}, {'weak_draw': True}, 0, ('BET', False)),
            ({'weak_draw': True}, {'made_hand_unlikely_to_change': True}, 0, ('BET', False)),

            # two vulnerable hands flop1 and flop2
            ({'made_nuts_but_vulnerable': True}, {'made_nuts_but_vulnerable': True}, 5, ('BET', True)),
        ])
    def test_analyse_action_on_flop_first_half(
            self, my_hand_rating_made_on_flop1,my_hand_rating_made_on_flop2, guy_to_right_bet_size, expected_res):
        """Testing everything up to and include # 1.5 + 1.5 in the comments of the function"""
        with (((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                             return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOF = mock.Mock()
            AMHOF.flopped_top_set_no_made_flush_straight_flop1 = False
            AMHOF.flopped_top_set_no_made_flush_straight_flop2 = False
            AMHOF.is_board_paired_on_flop1 = False
            AMHOF.is_board_paired_on_flop2 = False
            AMHOF.is_flush_completed_on_flop1 = False
            AMHOF.is_flush_completed_on_flop2 = False
            AMHOF.nut_house_on_flop1 = False
            AMHOF.nut_house_on_flop2 = False

            actual = afd.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                SPR_of_table, my_position, player_plaques, no_players_in_pot,
                                                pot_size, total_pot_including_bets)
            assert actual == expected_res

    @pytest.mark.parametrize(
        'my_hand_rating_made_on_flop1,my_hand_rating_made_on_flop2,'
        'has_it_been_three_bet,'
        'guy_to_right_bet_size,my_SPR,no_players_to_act_ahead_of_me,'
        'expected_res', [
            # 2 + (2 / 3.5 / 4) or 1.5 + (2 / 3.5 / 4)
            # I won't test all combi's just two of them to make sure the OR and AND statements flow as expected
            # no one to act ahead of me
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated':True}, False, 0, 10, 0, ('BET', False)),  # no one bet
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated': True}, False, 10, 10, 0, ('CALL', False)),  # someone bet
            ({'made_nuts_but_vulnerable': True}, {'strong_draw': True}, False, 0, 10, 0, ('BET', False)),  # same as above two but different combi
            ({'made_nuts_but_vulnerable': True}, {'strong_draw': True}, False, 10, 10, 0, ('CALL', False)),  # same as above two but different combi
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated': True}, True, 10, 10, 0,('FOLD', False)),  # someone bet, and three-bet
            # same as above but with players to act ahead of me
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated': True}, False, 0, 10, 2, ('CALL', False)),  # no one bet
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated': True}, False, 10, 10, 2, ('CALL', False)),  # someone one bet and my SPR is not in danger range
            ({'made_hand_but_pot_dominated': True}, {'made_hand_but_pot_dominated': True}, False, 10, 3, 2, ('FOLD', False)),  # someone one bet and my SPR is in danger range

            # EXACTLY the same as above but with flop1 and flop2 switched; some don't need testing as both hands rated the same
            ({'strong_draw': True}, {'made_nuts_but_vulnerable': True}, False, 0, 10, 0, ('BET', False)), # same as above two but different combi
            ({'strong_draw': True}, {'made_nuts_but_vulnerable': True}, False, 10, 10, 0, ('CALL', False)),# same as above two but different combi

            # # 3.5 + 4 ; draws on both flops
            # checked to me and I am last to act
            ({'strong_draw': True}, {'monster_draw': True}, False, 0, 0, 0, ('CALL', False)),
            # last to act, but someone bet, not 3-bet, SPR >= 3
            ({'monster_draw': True}, {'strong_draw': True}, False, 10, 10, 0, ('CALL', False)),
            # last to act, but someone bet, not 3-bet, SPR < 3
            ({'monster_draw': True}, {'strong_draw': True}, False, 10, 2, 0, ('FOLD', False)),
            # last to act, but someone 3-bet
            ({'monster_draw': True}, {'strong_draw': True}, True, 10, 10, 0, ('FOLD', False)),

            # 4 + 4
            # no one bet before me
            ({'monster_draw': True}, {'monster_draw': True}, True, 0, 10, 0, ('BET', False)),
            # someone bet
            ({'monster_draw': True}, {'monster_draw': True}, True, 10, 10, 0, ('CALL', False)),
        ])
    def test_analyse_action_on_flop_middle(
            self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2, has_it_been_three_bet,
            guy_to_right_bet_size, my_SPR, no_players_to_act_ahead_of_me, expected_res):
        """Testing everything below # 1.5 + 1.5 in the comments of the function"""
        with (((((mock.patch('poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards.TheFlop.detect_flop_nums_and_suit',
                             return_value=([[10, 'H'], [8, 'C'], [14, 'D']], [[10, 'H'], [8, 'C'], [12, 'D']]))))))):
            afd = AnalyseFlopDecision(guy_to_right_bet_size, pot_size,
                                      my_position, num_list, suit_list, big_blind)

            AMHOF = mock.Mock()
            AMHOF.flopped_top_set_no_made_flush_straight_flop1 = False
            AMHOF.flopped_top_set_no_made_flush_straight_flop2 = False
            AMHOF.is_board_paired_on_flop1 = False
            AMHOF.is_board_paired_on_flop2 = False
            AMHOF.is_flush_completed_on_flop1 = False
            AMHOF.is_flush_completed_on_flop2 = False
            AMHOF.nut_house_on_flop1 = False
            AMHOF.nut_house_on_flop2 = False

            actual = afd.analyse_action_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet)
            assert actual == expected_res
