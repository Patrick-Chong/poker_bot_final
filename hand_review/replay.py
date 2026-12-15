"""Run reconstructed flop and turn decisions without starting the desktop app."""
from .history import cards, validate
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_flop import FillHandOnFlop
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_turn import FillMyHandOnTurn
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseTurnDecision


def replay(*, position, pot, stack, top, bottom, hole, opponents, ahead,
           bettors, flop_action, flop_pot, blind=0.2, raised=False, in_position=False):
    """Run a single decision with street-start stacks, excluding short all-ins."""
    validate(hole, top, bottom)
    if len(top) not in (6, 8) or pot <= 0:
        raise ValueError('Expected a flop or turn and a positive pot')
    nums, suits = map(list, zip(*cards(hole)))
    info = dict(my_on_flop_action=flop_action, i_bet_on_flop=flop_action=='BET',
                opp_bet_on_flop=False, checked_on_flop=flop_action=='CALL',
                pos_of_bettor_on_flop=None, pot_size_on_flop=flop_pot,
                total_pot_incl_bets_on_flop=pot)
    flop = FillHandOnFlop(nums, suits, cards(top[:6]), cards(bottom[:6]), position, info)
    stacks = {int(k): v for k,v in opponents.items()}
    if not set(bettors).issubset(stacks) or position in stacks:
        raise ValueError('Invalid opponent positions')
    spr = {i: stacks.get(i, 0)/pot for i in range(1,7)}
    chips = {i: i in bettors for i in spr}
    facing = bool(bettors)
    if len(top)==6:
        x,y = flop.my_hand_ratings_on_both_flops(info)[-2:]
        engine = AnalyseFlopDecision(facing,pot,position,nums,suits,blind)
        return engine.analyse_action_on_flop(x,y,flop,facing,ahead,stack/pot,info,raised,
                                             spr,position,chips,len(stacks)+1,pot,in_position)
    turn = FillMyHandOnTurn(nums,suits,cards(top),cards(bottom),info,flop)
    x,y = turn.my_hand_ratings_on_both_turns()[-2:]
    engine = AnalyseTurnDecision(facing,pot,position,nums,suits,blind)
    return engine.analyse_action_on_turn(x,y,info,flop,turn,stack/pot,ahead,facing,raised,
                                         len(stacks)+1,in_position,spr,None,position,chips,False)
