"""
Shared pytest fixtures for poker bot testing.

Place this file in: /home/pchong/work/poker_bot_final/test_suite/conftest.py
"""

import pytest
import sys
from pathlib import Path

# Add the project root to Python path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseRiverDecision


# =============================================================================
# FLOP FIXTURES
# =============================================================================

@pytest.fixture
def flop_analyzer():
    """
    Factory fixture for analyzing hands on the flop.
    
    Usage:
        ratings1, ratings2, AMHOF = flop_analyzer(
            num_list, suit_list, flop1, flop2, my_position, extra_information
        )
    """
    def _analyze(num_list, suit_list, flop1, flop2, my_position, extra_information):
        AMHOF = FillHandOnFlop(num_list, suit_list, flop1, flop2, my_position, extra_information)
        
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
        hand_ratings_board1_summary, hand_ratings_board2_summary = \
            AMHOF.my_hand_ratings_on_both_flops(extra_information)
        
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOF
    
    return _analyze


@pytest.fixture
def flop_decision_maker():
    """
    Factory fixture for making flop decisions.
    
    Usage:
        action, check_raise = flop_decision_maker(
            guy_to_right_bet_size, pot_size, my_position, ...
        )
    """
    def _decide(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                hand_ratings_flop1_summary, hand_ratings_flop2_summary, AMHOF,
                extra_information, no_players_to_act_ahead_of_me, my_SPR_before_any_betting,
                has_it_been_three_bet, no_players_in_pot, SPR_of_table_not_including_me,
                am_i_in_position_to_bettor, chips_detection):
        
        AFD = AnalyseFlopDecision(guy_to_right_bet_size, pot_size, my_position, 
                                  num_list, suit_list, big_blind)
        
        action_on_flop, check_raise_hand_condition = AFD.analyse_action_on_flop(
            hand_ratings_flop1_summary, hand_ratings_flop2_summary,
            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
            my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
            SPR_of_table_not_including_me, my_position, chips_detection, 
            no_players_in_pot, pot_size, am_i_in_position_to_bettor
        )
        
        return action_on_flop, check_raise_hand_condition
    
    return _decide


# =============================================================================
# TURN FIXTURES
# =============================================================================

@pytest.fixture
def turn_analyzer():
    """
    Factory fixture for analyzing hands on the turn.
    """
    def _analyze(num_list, suit_list, flop1, flop2, turn1, turn2, my_position, extra_information):
        AMHOT = FillMyHandOnTurn(num_list, suit_list, flop1, flop2, turn1, turn2, 
                                  my_position, extra_information)
        
        my_hand_rating_made_on_board1, my_hand_rating_made_on_board2, \
        my_hand_rating_draw_on_board1, my_hand_rating_draw_on_board2, \
        hand_ratings_board1_summary, hand_ratings_board2_summary = \
            AMHOT.my_hand_ratings_on_both_boards(extra_information)
        
        return hand_ratings_board1_summary, hand_ratings_board2_summary, AMHOT
    
    return _analyze


@pytest.fixture
def turn_decision_maker():
    """
    Factory fixture for making turn decisions.
    """
    def _decide(guy_to_right_bet_size, pot_size, my_position, num_list, suit_list, big_blind,
                hand_ratings_turn1_summary, hand_ratings_turn2_summary, AMHOT,
                extra_information, no_players_to_act_ahead_of_me, my_SPR_before_any_betting,
                has_it_been_three_bet, no_players_in_pot, SPR_of_table_not_including_me,
                am_i_in_position_to_bettor, chips_detection):
        
        ATD = AnalyseTurnDecision(guy_to_right_bet_size, pot_size, my_position,
                                  num_list, suit_list, big_blind)
        
        action_on_turn = ATD.analyse_action_on_turn(
            hand_ratings_turn1_summary, hand_ratings_turn2_summary,
            AMHOT, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
            my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
            SPR_of_table_not_including_me, my_position, chips_detection,
            no_players_in_pot, pot_size, am_i_in_position_to_bettor
        )
        
        return action_on_turn
    
    return _decide


# =============================================================================
# HELPER FIXTURES
# =============================================================================

@pytest.fixture
def default_chips_detection():
    """Standard chips detection dict with all players having chips"""
    return {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}


@pytest.fixture
def default_extra_info():
    """Default extra_information dictionary"""
    return {
        'my_on_flop_action': 'FOLD',
        'i_bet_on_flop': False,
        'opp_bet_on_flop': False,
        'checked_on_flop': False,
        'pos_of_bettor_on_flop': None,
        'i_bet_on_turn': False,
        'opp_bet_on_turn': False,
        'checked_on_turn': False,
        'pos_of_bettor_on_turn': None,
    }


@pytest.fixture
def standard_big_blind():
    """Standard big blind of 0.2"""
    return 0.2


# Common SPR values for parametrized tests
SPR_SHALLOW = 2.5
SPR_MEDIUM_LOW = 5.0
SPR_MEDIUM = 7.5
SPR_MEDIUM_HIGH = 9.0
SPR_DEEP = 12.0
