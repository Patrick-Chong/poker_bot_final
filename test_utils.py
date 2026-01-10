"""
Test utilities and helper functions for poker bot testing.

This module provides:
- Hand and board builders for cleaner test code
- Assertion helpers for common checks
- Data generators for test scenarios
- Helper functions to reduce boilerplate
"""

from typing import List, Tuple, Dict, Any


# =============================================================================
# CARD AND HAND BUILDERS
# =============================================================================

def make_hand(cards_str: str) -> Tuple[List[int], List[str]]:
    """
    Create num_list and suit_list from compact string representation.
    
    Args:
        cards_str: String like "AhAcTh8h7d6h" representing 6 cards
                  Ranks: A,K,Q,J,T,9,8,7,6,5,4,3,2
                  Suits: h,c,d,s (case insensitive)
    
    Returns:
        Tuple of (num_list, suit_list)
        Example: ([14,14,10,8,7,6], ['H','C','H','H','D','H'])
    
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
    
    if len(cards_str) % 2 != 0:
        raise ValueError(f"Invalid hand string '{cards_str}': must have even length")
    
    nums, suits = [], []
    for i in range(0, len(cards_str), 2):
        rank_char = cards_str[i].upper()
        suit_char = cards_str[i+1].upper()
        
        if rank_char not in CARD_RANKS:
            raise ValueError(f"Invalid rank '{rank_char}' at position {i}")
        if suit_char not in ['H', 'C', 'D', 'S']:
            raise ValueError(f"Invalid suit '{suit_char}' at position {i+1}")
        
        nums.append(CARD_RANKS[rank_char])
        suits.append(suit_char)
    
    return nums, suits


def make_board(board_str: str) -> List[List]:
    """
    Create board representation from compact string.
    
    Args:
        board_str: String like "Ts9d5c" representing 3 cards (flop)
                  or "Ts9d5c4h" for 4 cards (turn)
                  or "Ts9d5c4h2s" for 5 cards (river)
    
    Returns:
        List of [rank, suit] pairs
        Example: [[10,'S'], [9,'D'], [5,'C']]
    
    Example:
        >>> make_board("AhKcQd")
        [[14, 'H'], [13, 'C'], [12, 'D']]
    """
    CARD_RANKS = {
        'A': 14, 'K': 13, 'Q': 12, 'J': 11, 'T': 10,
        '9': 9, '8': 8, '7': 7, '6': 6, '5': 5, '4': 4, '3': 3, '2': 2
    }
    
    if len(board_str) % 2 != 0:
        raise ValueError(f"Invalid board string '{board_str}': must have even length")
    
    board = []
    for i in range(0, len(board_str), 2):
        rank_char = board_str[i].upper()
        suit_char = board_str[i+1].upper()
        
        if rank_char not in CARD_RANKS:
            raise ValueError(f"Invalid rank '{rank_char}' at position {i}")
        if suit_char not in ['H', 'C', 'D', 'S']:
            raise ValueError(f"Invalid suit '{suit_char}' at position {i+1}")
        
        board.append([CARD_RANKS[rank_char], suit_char])
    
    return board


def card_to_str(card: List) -> str:
    """
    Convert [rank, suit] to string representation.
    
    Example:
        >>> card_to_str([14, 'H'])
        'Ah'
    """
    RANK_CHARS = {
        14: 'A', 13: 'K', 12: 'Q', 11: 'J', 10: 'T',
        9: '9', 8: '8', 7: '7', 6: '6', 5: '5', 4: '4', 3: '3', 2: '2'
    }
    return f"{RANK_CHARS[card[0]]}{card[1].lower()}"


def board_to_str(board: List[List]) -> str:
    """
    Convert board to string representation.
    
    Example:
        >>> board_to_str([[14,'H'], [13,'C'], [12,'D']])
        'AhKcQd'
    """
    return ''.join(card_to_str(card) for card in board)


# =============================================================================
# DATA STRUCTURE BUILDERS
# =============================================================================

def make_default_extra_info(**overrides) -> Dict[str, Any]:
    """
    Create default extra_information dict with optional overrides.
    
    Args:
        **overrides: Key-value pairs to override defaults
    
    Returns:
        Complete extra_information dictionary
    
    Example:
        >>> make_default_extra_info(opp_bet_on_flop=True, pos_of_bettor_on_flop=3)
        {
            'my_on_flop_action': 'FOLD',
            'i_bet_on_flop': False,
            'opp_bet_on_flop': True,
            'checked_on_flop': False,
            'pos_of_bettor_on_flop': 3,
            ...
        }
    """
    info = {
        # Flop actions
        'my_on_flop_action': 'FOLD',
        'i_bet_on_flop': False,
        'opp_bet_on_flop': False,
        'checked_on_flop': False,
        'pos_of_bettor_on_flop': None,
        
        # Turn actions
        'i_bet_on_turn': False,
        'opp_bet_on_turn': False,
        'checked_on_turn': False,
        'pos_of_bettor_on_turn': None,
        
        # River actions  
        'i_bet_on_river': False,
        'opp_bet_on_river': False,
        'checked_on_river': False,
        'pos_of_bettor_on_river': None,
    }
    info.update(overrides)
    return info


def make_spr_dict(positions_and_sprs: Dict[int, float]) -> Dict[int, float]:
    """
    Create SPR dictionary for opponents.
    
    Args:
        positions_and_sprs: Dict mapping position (1-6) to SPR value
    
    Returns:
        SPR dictionary
    
    Example:
        >>> make_spr_dict({1: 10.5, 2: 8.3, 3: 15.2})
        {1: 10.5, 2: 8.3, 3: 15.2}
    """
    return positions_and_sprs


def make_chips_detection(all_have_chips: bool = True, **overrides) -> Dict[int, bool]:
    """
    Create chips_detection dictionary.
    
    Args:
        all_have_chips: If True, all positions have chips (False values)
        **overrides: Specific positions to override
    
    Returns:
        Chips detection dictionary
    
    Example:
        >>> make_chips_detection(all_have_chips=True, 3=True, 5=True)
        {1: False, 2: False, 3: True, 4: False, 5: True, 6: False}
    """
    base_value = False if all_have_chips else True
    chips = {i: base_value for i in range(1, 7)}
    chips.update(overrides)
    return chips


# =============================================================================
# SCENARIO BUILDERS
# =============================================================================

class ScenarioBuilder:
    """
    Fluent interface for building test scenarios.
    
    Example:
        >>> scenario = (ScenarioBuilder()
        ...     .with_hand("AhAcTh8h7d6h")
        ...     .with_boards("Ts9d5c", "Qs5h3h")
        ...     .with_position(4)
        ...     .with_pot_size(3.2)
        ...     .with_spr(8.0)
        ...     .build())
    """
    
    def __init__(self):
        self.data = {
            'num_list': None,
            'suit_list': None,
            'flop1': None,
            'flop2': None,
            'turn1': None,
            'turn2': None,
            'river1': None,
            'river2': None,
            'my_position': 4,
            'pot_size': 3.0,
            'big_blind': 0.2,
            'my_SPR_before_any_betting': 10.0,
            'no_players_in_pot': 6,
            'no_players_to_act_ahead_of_me': 0,
            'guy_to_right_bet_size': False,
            'has_it_been_three_bet': False,
            'am_i_in_position_to_bettor': False,
            'SPR_of_table_not_including_me': {},
            'chips_detection': make_chips_detection(),
            'extra_information': make_default_extra_info(),
        }
    
    def with_hand(self, hand_str: str) -> 'ScenarioBuilder':
        """Set hole cards from string"""
        self.data['num_list'], self.data['suit_list'] = make_hand(hand_str)
        return self
    
    def with_boards(self, flop1_str: str, flop2_str: str) -> 'ScenarioBuilder':
        """Set both flops from strings"""
        self.data['flop1'] = make_board(flop1_str)
        self.data['flop2'] = make_board(flop2_str)
        return self
    
    def with_turn_cards(self, turn1_str: str, turn2_str: str) -> 'ScenarioBuilder':
        """Set turn cards from strings"""
        self.data['turn1'] = make_board(turn1_str)[-1]  # Last card only
        self.data['turn2'] = make_board(turn2_str)[-1]
        return self
    
    def with_river_cards(self, river1_str: str, river2_str: str) -> 'ScenarioBuilder':
        """Set river cards from strings"""
        self.data['river1'] = make_board(river1_str)[-1]  # Last card only
        self.data['river2'] = make_board(river2_str)[-1]
        return self
    
    def with_position(self, position: int) -> 'ScenarioBuilder':
        """Set hero's position (1-6)"""
        self.data['my_position'] = position
        return self
    
    def with_pot_size(self, pot_size: float) -> 'ScenarioBuilder':
        """Set pot size"""
        self.data['pot_size'] = pot_size
        return self
    
    def with_spr(self, spr: float) -> 'ScenarioBuilder':
        """Set hero's SPR"""
        self.data['my_SPR_before_any_betting'] = spr
        return self
    
    def with_opponent_sprs(self, spr_dict: Dict[int, float]) -> 'ScenarioBuilder':
        """Set opponent SPRs"""
        self.data['SPR_of_table_not_including_me'] = spr_dict
        return self
    
    def with_num_players(self, num: int) -> 'ScenarioBuilder':
        """Set number of players in pot"""
        self.data['no_players_in_pot'] = num
        return self
    
    def facing_bet(self, bettor_position: int = None) -> 'ScenarioBuilder':
        """Scenario where opponent has bet"""
        self.data['guy_to_right_bet_size'] = True
        if bettor_position:
            self.data['extra_information']['pos_of_bettor_on_flop'] = bettor_position
            self.data['extra_information']['opp_bet_on_flop'] = True
        return self
    
    def in_position_to_bettor(self) -> 'ScenarioBuilder':
        """Hero is in position to the bettor"""
        self.data['am_i_in_position_to_bettor'] = True
        return self
    
    def build(self) -> Dict[str, Any]:
        """Return the complete scenario data"""
        return self.data.copy()


# =============================================================================
# ASSERTION HELPERS
# =============================================================================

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
    
    @staticmethod
    def assert_action_in(action: str, valid_actions: List[str], message: str = None):
        """Assert action is one of the valid options"""
        msg = message or f"Expected one of {valid_actions}, got {action}"
        assert action in valid_actions, msg


class HandAssertions:
    """Helper assertions for hand detection"""
    
    @staticmethod
    def assert_has_nut_hand(AMHOF, board_num: int = 1):
        """Assert that a nut hand was detected on specified board"""
        if board_num == 1:
            assert any([
                AMHOF.flopped_nut_house_on_flop1,
                AMHOF.flopped_nut_flush_flop1,
                AMHOF.flopped_nut_straight_on_flop1,
            ]), "Should detect nut hand on board 1"
        else:
            assert any([
                AMHOF.flopped_nut_house_on_flop2,
                AMHOF.flopped_nut_flush_flop2,
                AMHOF.flopped_nut_straight_on_flop2,
            ]), "Should detect nut hand on board 2"
    
    @staticmethod
    def assert_has_draw(AMHOF, board_num: int = 1):
        """Assert that a draw was detected on specified board"""
        if board_num == 1:
            assert any([
                AMHOF.flopped_any_flush_draw_flop1,
                AMHOF.flopped_any_straight_draw_flop1,
                AMHOF.flopped_any_wrap_draw_flop1,
            ]), "Should detect draw on board 1"
        else:
            assert any([
                AMHOF.flopped_any_flush_draw_flop2,
                AMHOF.flopped_any_straight_draw_flop2,
                AMHOF.flopped_any_wrap_draw_flop2,
            ]), "Should detect draw on board 2"


# =============================================================================
# TEST DATA GENERATORS
# =============================================================================

def generate_spr_scenarios():
    """Generate common SPR test scenarios"""
    return [
        (2.0, "shallow"),
        (5.0, "medium-low"),
        (7.5, "medium"),
        (10.0, "medium-high"),
        (15.0, "deep"),
        (25.0, "very-deep"),
    ]


def generate_position_scenarios():
    """Generate position test scenarios"""
    return [
        (1, "SB", True),   # Small blind, OOP
        (2, "BB", True),   # Big blind, OOP  
        (3, "EP", True),   # Early position, OOP
        (4, "MP", False),  # Middle position, could be IP or OOP
        (5, "CO", False),  # Cutoff, IP
        (6, "BTN", False), # Button, IP
    ]


# =============================================================================
# DEBUGGING HELPERS
# =============================================================================

def print_scenario_summary(scenario_data: Dict[str, Any]):
    """Print a human-readable summary of scenario data"""
    print("
=== SCENARIO SUMMARY ===")
    
    if scenario_data.get('num_list') and scenario_data.get('suit_list'):
        hand = "".join([
            card_to_str([n, s]) 
            for n, s in zip(scenario_data['num_list'], scenario_data['suit_list'])
        ])
        print(f"Hand: {hand}")
    
    if scenario_data.get('flop1'):
        print(f"Flop 1: {board_to_str(scenario_data['flop1'])}")
    if scenario_data.get('flop2'):
        print(f"Flop 2: {board_to_str(scenario_data['flop2'])}")
    
    print(f"Position: {scenario_data.get('my_position')}")
    print(f"Pot Size: ${scenario_data.get('pot_size')}")
    print(f"SPR: {scenario_data.get('my_SPR_before_any_betting')}")
    print(f"Players: {scenario_data.get('no_players_in_pot')}")
    print("=" * 30)
