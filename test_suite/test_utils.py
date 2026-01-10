"""
Test utilities and helper functions for poker bot testing.

Place this file in: /home/pchong/work/poker_bot_final/test_suite/test_utils.py
"""

from typing import List, Tuple, Dict, Any


def make_hand(cards_str: str) -> Tuple[List[int], List[str]]:
    """
    Create num_list and suit_list from compact string representation.
    
    Args:
        cards_str: String like "AhAcTh8h7d6h" representing 6 cards
                  Ranks: A,K,Q,J,T,9,8,7,6,5,4,3,2
                  Suits: h,c,d,s (case insensitive)
    
    Returns:
        Tuple of (num_list, suit_list)
    
    Example:
        >>> num_list, suit_list = make_hand("AhKcQd")
        >>> num_list
        [14, 13, 12]
        >>> suit_list
        ['H', 'C', 'D']
    """
    CARD_RANKS = {
        'A': 14, 'K': 13, 'Q': 12, 'J': 11, 'T': 10,
        '9': 9, '8': 8, '7': 7, '6': 6, '5': 5, '4': 4, '3': 3, '2': 2
    }
    
    nums, suits = [], []
    for i in range(0, len(cards_str), 2):
        rank_char = cards_str[i].upper()
        suit_char = cards_str[i+1].upper()
        nums.append(CARD_RANKS[rank_char])
        suits.append(suit_char)
    
    return nums, suits


def make_board(board_str: str) -> List[List]:
    """
    Create board representation from compact string.
    
    Args:
        board_str: String like "Ts9d5c" representing 3 cards (flop)
    
    Returns:
        List of [rank, suit] pairs
    
    Example:
        >>> make_board("AhKcQd")
        [[14, 'H'], [13, 'C'], [12, 'D']]
    """
    CARD_RANKS = {
        'A': 14, 'K': 13, 'Q': 12, 'J': 11, 'T': 10,
        '9': 9, '8': 8, '7': 7, '6': 6, '5': 5, '4': 4, '3': 3, '2': 2
    }
    
    board = []
    for i in range(0, len(board_str), 2):
        rank_char = board_str[i].upper()
        suit_char = board_str[i+1].upper()
        board.append([CARD_RANKS[rank_char], suit_char])
    
    return board


def make_default_extra_info(**overrides) -> Dict[str, Any]:
    """
    Create default extra_information dict with optional overrides.
    
    Example:
        >>> make_default_extra_info(opp_bet_on_flop=True)
        {'my_on_flop_action': 'FOLD', 'opp_bet_on_flop': True, ...}
    """
    info = {
        'my_on_flop_action': 'FOLD',
        'i_bet_on_flop': False,
        'opp_bet_on_flop': False,
        'checked_on_flop': False,
        'pos_of_bettor_on_flop': None,
        'i_bet_on_turn': False,
        'opp_bet_on_turn': False,
        'checked_on_turn': False,
        'pos_of_bettor_on_turn': None,
        'i_bet_on_river': False,
        'opp_bet_on_river': False,
        'checked_on_river': False,
        'pos_of_bettor_on_river': None,
    }
    info.update(overrides)
    return info


def make_chips_detection(all_have_chips: bool = True, **overrides) -> Dict[int, bool]:
    """
    Create chips_detection dictionary.
    
    Example:
        >>> make_chips_detection()
        {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}
    """
    base_value = False if all_have_chips else True
    chips = {i: base_value for i in range(1, 7)}
    chips.update(overrides)
    return chips


def make_spr_dict(positions_and_sprs: Dict[int, float]) -> Dict[int, float]:
    """Create SPR dictionary for opponents."""
    return positions_and_sprs


class ActionAssertions:
    """Helper assertions for poker actions"""
    
    @staticmethod
    def assert_aggressive(action: str, message: str = None):
        """Assert action is BET or RAISE"""
        msg = message or f"Expected aggressive action (BET/RAISE), got {action}"
        assert action in ['BET', 'RAISE'], msg
    
    @staticmethod
    def assert_passive(action: str, message: str = None):
        """Assert action is CALL or CHECK"""
        msg = message or f"Expected passive action (CALL/CHECK), got {action}"
        assert action in ['CALL', 'CHECK'], msg
    
    @staticmethod
    def assert_not_fold(action: str, message: str = None):
        """Assert action is anything but fold"""
        msg = message or f"Should not fold but got FOLD"
        assert action != 'FOLD', msg
