import pytest
import mock

from poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop import ShouldWePlayThisPreFlopHand, RunPreFlop


class TestShouldWePlayThisPreFlopHand:

    @pytest.mark.parametrize('double_suited_ace_or_king_with_one_ace_suited_f,four_high_cards_above_10_with_an_ace_f,wrap_to_ace_f,'
                             'number_of_wraps_to_at_least_9_f,high_pair_at_least_Q_f,'
                             'triple_suited_to_ace_jack_f,single_suited_ace_f,double_suited_f,'
                             'medium_pair_at_least_7_f,single_suited_king_f,double_suited_both_J_high_at_least_f,'
                             'no_of_pair_above_10_f,four_running_cards_with_at_most_three_gap,expected_res', [
        # Combos of AK double suited
        (True, False, True, 2, False, False, False, False, False, False, False, 1, False, True),
        # Same as above but the other combi
        (True, False, True, 0, True, False, False, False, False, False, False, 0, False, True),
        # Triple suited to AJ
        (False, False, True, 0, True, True, False, False, False, False, False, 0, False, True),
        # Double suited to A X
        (False, True, False, 0, False, False, True, True, True, False, False, 0, False, True),
        # Double suited to K J
        (False, True, False, 0, False, False, False, False, False, True, True, 2, False, True),
        # Three pair
        (False, True, False, 0, False, False, False, False, True, False, True, 2, False, True),
        # Two pairs 10 or above double suited
        (False, False, False, 0, False, False, False, False, False, False, True, 2, False, True),
        # Same as above but different combi
        (False, False, False, 0, False, False, False, False, False, False, False, 2, True, True),
    ])
    def test_does_my_hand_meet_5k_strat(self, double_suited_ace_or_king_with_one_ace_suited_f,four_high_cards_above_10_with_an_ace_f,wrap_to_ace_f,
                                        number_of_wraps_to_at_least_9_f,high_pair_at_least_Q_f, triple_suited_to_ace_jack_f,
                                        single_suited_ace_f,double_suited_f, medium_pair_at_least_7_f,single_suited_king_f,
                                        double_suited_both_J_high_at_least_f, no_of_pair_above_10_f,four_running_cards_with_at_most_three_gap,
                                        expected_res):

        swptpfh = ShouldWePlayThisPreFlopHand(5, [1, 1, 1, 1, 1, 1], ['S', 'S', 'S', 'S', 'S', 'S'])
        swptpfh.double_suited_ace_or_king_with_one_ace_suited_f = double_suited_ace_or_king_with_one_ace_suited_f
        swptpfh.four_high_cards_above_10_with_an_ace_f = four_high_cards_above_10_with_an_ace_f
        swptpfh.wrap_to_ace_f = wrap_to_ace_f
        swptpfh.number_of_wraps_to_at_least_9_f = number_of_wraps_to_at_least_9_f
        swptpfh.high_pair_at_least_Q_f = high_pair_at_least_Q_f
        swptpfh.triple_suited_to_ace_jack_f = triple_suited_to_ace_jack_f
        swptpfh.single_suited_ace_f = single_suited_ace_f
        swptpfh.double_suited_f = double_suited_f
        swptpfh.medium_pair_at_least_7_f = medium_pair_at_least_7_f
        swptpfh.single_suited_king_f = single_suited_king_f
        swptpfh.double_suited_both_J_high_at_least_f = double_suited_both_J_high_at_least_f
        swptpfh.no_of_pair_above_10_f = no_of_pair_above_10_f
        swptpfh.four_running_cards_with_at_most_three_gap = four_running_cards_with_at_most_three_gap

        actual_res = swptpfh.does_my_hand_meet_5k_strat()
        assert actual_res == expected_res

    @pytest.mark.parametrize(
        'single_suited_pair_of_kings,four_running_cards_with_at_most_three_gap,'
        'three_running_cards_with_at_most_three_gaps_f,single_suited_ace_f,'
        'high_pair_at_least_Q_f,two_pair_at_least_10_f,is_three_card_wrap_plus_pair_in_my_hand,'
        'six_cards_connected,double_suited_ace_or_king_with_one_ace_suited_f,'
        'expected_res', [
            # 1) Pair of kings, double suited with one suited to king + Four running cards to king with one gap
            (True, True, False, False, False, False, False, False, False, True),
            # 4) KK double suited with three lower running cards with a max gap of 3 between three cards.
            (True, False, True, False, False, False, False, False, False, True),
            # 5) # Suited ace with one high pair Q+
            (False, False, False, True, True, False, False, False, False, True),
            # 6) Suited ace with two pair above 10
            (False, False, False, True, False, True, False, False, False, True),
            # 8) Suited ace + pair + 3 card wrap that involves the pair (i.e. wrap plus pair!)
            (False, False, False, True, False, False, True, False, False, True),
            # 9) All 6 cards connected
            (False, True, False, False, False, False, False, False, True, True),
        ])
    def test_extra_pre_flop_hands_to_play(self,single_suited_pair_of_kings,four_running_cards_with_at_most_three_gap,
                                          three_running_cards_with_at_most_three_gaps_f,single_suited_ace_f,
                                          high_pair_at_least_Q_f,two_pair_at_least_10_f,is_three_card_wrap_plus_pair_in_my_hand,
                                          six_cards_connected,double_suited_ace_or_king_with_one_ace_suited_f,
                                          expected_res):
        swptpfh = ShouldWePlayThisPreFlopHand(5, [1, 1, 1, 1, 1, 1], ['S', 'S', 'S', 'S', 'S', 'S'])
        swptpfh.single_suited_pair_of_kings = single_suited_pair_of_kings
        swptpfh.four_running_cards_with_at_most_three_gap = four_running_cards_with_at_most_three_gap
        swptpfh.three_running_cards_with_at_most_three_gaps_f = three_running_cards_with_at_most_three_gaps_f
        swptpfh.single_suited_ace_f = single_suited_ace_f
        swptpfh.high_pair_at_least_Q_f = high_pair_at_least_Q_f
        swptpfh.two_pair_at_least_10_f = two_pair_at_least_10_f
        swptpfh.is_three_card_wrap_plus_pair_in_my_hand = is_three_card_wrap_plus_pair_in_my_hand
        swptpfh.six_cards_connected = six_cards_connected
        swptpfh.double_suited_ace_or_king_with_one_ace_suited_f = double_suited_ace_or_king_with_one_ace_suited_f

        actual_res = swptpfh.extra_pre_flop_hands_to_play()
        assert actual_res == expected_res


class TestRunPreFlop:

    @pytest.mark.parametrize(
        'guy_to_right_bet_size,has_it_been_three_bet,expected_res', [
            # limped
            (False, False, 'limped'),
            # bet
            (True, False, 'bet'),
            # three_bet
            (True, True, 'three_bet'),
        ])
    def test_limped_or_3_bet_to_me_pre_flop(self, guy_to_right_bet_size,has_it_been_three_bet,expected_res):
        rpf = RunPreFlop(6, [10, 9, 8, 7, 6, 5], ['S', 'S', 'S', 'S', 'S', 'S'], 0.6, 10, guy_to_right_bet_size,
                         has_it_been_three_bet)
        rpf.guy_to_right_bet_size = guy_to_right_bet_size
        rpf.has_it_been_three_bet = has_it_been_three_bet

        actual_res = rpf.limped_or_3_bet_to_me_pre_flop()
        assert actual_res == expected_res

    @pytest.mark.parametrize(
        'limped_or_3_bet_to_me_pre_flop,does_my_hand_meet_5k_strat,extra_pre_flop_hands_to_play,'
        'double_suited_aces_f, aces_with_other_high_cards_double_suited_f, '
        'double_suited_ace_or_king_with_one_ace_suited_f,'
        'four_high_cards_above_10_with_ace_double_suited_f,'
        'four_high_cards_above_10_with_an_ace_f, aces_with_one_other_high_pair_double_suited_f,'
        'my_position, guy_to_right_bet_size,has_it_been_three_bet,expected_res', [
            # 1) Very strong hands- willing to get it all in pre_flop with these hands
            # double_suited_aces_f
            # ('limped', False, False, True, False, False, False, False, False, 6, False, False, 'BET'),
            # # aces_with_other_high_cards_double_suited_f
            ('limped', False, False, False, True, False, False, False, False, 6, False, False, 'BET'),
            # double_suited_ace_or_king_with_one_ace_suited_f and four_high_cards_above_10_with_an_ace_f
            ('limped', False, False, False, False, True, False, True, False, 6, False, False, 'BET'),

            # December 2024 hand: four_high_cards_above_10_with_ace_double_suited_f
            # I'm in premium pos and limped
            ('limped', False, False, False, False, False, True, False, False, 6, False, False, 'BET'),
            # Same and it has been bet
            ('bet', False, False, False, False, False, True, False, False, 6, False, False, 'BET'),
            # Same and it has been three_bet
            ('three_bet', False, False, False, False, False, True, False, False, 6, False, True, 'CALL'),
            # I am not in premium position
            # limped
            ('limped', False, False, False, False, False, True, False, False, 3, False, False, 'BET'),
            # bet
            ('bet', False, False, False, False, False, True, False, False, 3, False, False, 'CALL'),

            # 2) 5k strat hands
            # Met conditions and limped before me
            ('limped', True, False, False, False, False, False,  False, True, 6, False, False, 'BET'),
            ('bet', True, False, False, False, False, False, False, True, 6, False, False, 'CALL'),
            ('three_bet', True, False, False, False, False, False, False, True, 6, False, False, 'CALL'),

            # 3) extra_pre_flop_hands_to_play
            # I am in premium positions 5 or 6
            ('limped', False, True, False, False, False, False, False, False, 6, False, False, 'BET'),
            ('bet', False, True, False, False, False, False, False, False, 6, False, False, 'CALL'),
            # I am NOT in premium positions 5 or 6
            ('limped', False, True, False, False, False, False, False, False, 3, False, False, 'CALL'),

            # pre_flop hand not strong enough, FOLD
            ('bet', False, False, False, False, False, False, False, False, 3, False, False, 'FOLD'),
        ])
    def test_action_pre_flop(self, limped_or_3_bet_to_me_pre_flop,does_my_hand_meet_5k_strat,extra_pre_flop_hands_to_play,
        double_suited_aces_f, aces_with_other_high_cards_double_suited_f,
        double_suited_ace_or_king_with_one_ace_suited_f, four_high_cards_above_10_with_ace_double_suited_f,
        four_high_cards_above_10_with_an_ace_f, aces_with_one_other_high_pair_double_suited_f,
        my_position, guy_to_right_bet_size,has_it_been_three_bet,expected_res):

        rpf = RunPreFlop(my_position, [7, 7, 7, 7, 7, 7], ['S', 'S', 'S', 'S', 'S', 'S'], 0.6,
                         10, guy_to_right_bet_size, has_it_been_three_bet)
        rpf.limped_or_3_bet_to_me_pre_flop = limped_or_3_bet_to_me_pre_flop
        rpf.has_it_been_three_bet = has_it_been_three_bet
        rpf.does_my_hand_meet_5k_strat = does_my_hand_meet_5k_strat
        rpf.extra_pre_flop_hands_to_play = extra_pre_flop_hands_to_play
        rpf.double_suited_aces_f = double_suited_aces_f
        rpf.aces_with_other_high_cards_double_suited_f = aces_with_other_high_cards_double_suited_f
        rpf.double_suited_ace_or_king_with_one_ace_suited_f = double_suited_ace_or_king_with_one_ace_suited_f
        rpf.four_high_cards_above_10_with_ace_double_suited_f = four_high_cards_above_10_with_ace_double_suited_f
        rpf.four_high_cards_above_10_with_an_ace_f = four_high_cards_above_10_with_an_ace_f
        rpf.aces_with_one_other_high_pair_double_suited_f = aces_with_one_other_high_pair_double_suited_f
        rpf.my_position = my_position
        rpf.has_it_been_three_bet = has_it_been_three_bet

        actual_res = rpf.action_pre_flop(limped_or_3_bet_to_me_pre_flop, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)
        assert actual_res == expected_res

    @pytest.mark.parametrize(
        'action_pre_flop,guy_to_right_bet_size,limped_or_3_bet_to_me_pre_flop,expected_res', [
            # pre_flop_action == 'BET'
            ('BET', True, 'limped', ('BET', {'i_bet_pre_flop':True, 'opp_bet_pre_flop':False, 'opp_three_bet_pre_flop':False})),
            # pre_flop_action == 'CALL', limped_or_3_bet_to_me_pre_flop='bet'
            ('CALL', True, 'bet', ('CALL', {'i_bet_pre_flop': False, 'opp_bet_pre_flop': True, 'opp_three_bet_pre_flop': False})),
            # pre_flop_action == 'CALL', limped_or_3_bet_to_me_pre_flop in 'three_bet', 'four_bet'
            ('CALL', True, 'three_bet',('CALL', {'i_bet_pre_flop': False, 'opp_bet_pre_flop': False, 'opp_three_bet_pre_flop': True})),
            # pre_flop_action == 'CALL', limped_or_3_bet_to_me_pre_flop = limped
            ('CALL', True, 'limped', ('CALL', {'i_bet_pre_flop': False, 'opp_bet_pre_flop': False, 'opp_three_bet_pre_flop': False, 'limped_pre_flop': True})),
            # no one bet and it is a FOLD from me because my hand doesn't meet anything, so CHECKING
            ('FOLD', False, 'limped', ('CALL', {'i_bet_pre_flop': False, 'opp_bet_pre_flop': False,'opp_three_bet_pre_flop': False})),
        ])
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop.RunPreFlop.limped_or_3_bet_to_me_pre_flop')
    @mock.patch('poker_bot_final.analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop.RunPreFlop.action_pre_flop')
    def test_pre_flop_action(self, mock_action_pre_flop, mock_limped_or_3_bet_to_me_pre_flop,
                             action_pre_flop,guy_to_right_bet_size,limped_or_3_bet_to_me_pre_flop,expected_res):
        rpf = RunPreFlop(6, [7, 7, 7, 7, 7, 7], ['S', 'S', 'S', 'S', 'S', 'S'], 0.6,
                         10, guy_to_right_bet_size, False)
        rpf.guy_to_right_bet_size = guy_to_right_bet_size
        mock_action_pre_flop.return_value = action_pre_flop
        mock_limped_or_3_bet_to_me_pre_flop.return_value = limped_or_3_bet_to_me_pre_flop
        actual_res = rpf.pre_flop_action(False, False)
        assert actual_res == expected_res