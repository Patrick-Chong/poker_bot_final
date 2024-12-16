#
# # Test generating num_list and suit_list
from poker_bot_final.all_steps_with_coordinates_laptop_only.step_2_my_hand.generate_num_and_suit_list import generate_num_list_from_my_hand
num_list, suit_list = generate_num_list_from_my_hand()
print(num_list, suit_list)
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_3_stack_sizes.my_stack import get_stack_sizes
# print(get_stack_sizes(4, {1: False, 2: False, 3: False, 4: False, 5: False, 6: False}, 6))
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_4_determine_street.flop_turn_river import FlopTurnRiver
# x = FlopTurnRiver()
# what_street_we_on = x.determine_on_what_street()
# print(what_street_we_on)
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_5_how_muchbet_and_in_pot.pot_size_and_action_behind import PotSizeAndActionBehindMe
# x = PotSizeAndActionBehindMe(1)
# print(f'total bet amount under the pot is: {x.total_bet_amount_under_pot()}')
# print(f'the pot size is: {x.pot_size(0.6, pre_flop=True if what_street_we_on=="pre_flop_play" else False)}')
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_6_number_of_players_in_pot.num_of_players_in_pot import PlayersLeftInPot
# x = PlayersLeftInPot()
# print(f"fold_tracker is {x.detect_if_cards_in_hand(2)}")
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
# mtta = IsItMyTurnToAct()
# print(mtta.is_it_my_turn_to_act())
#
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_8_flop_turn_river_cards.flop_turn_river_cards import TheFlop, TheTurn, TheRiver
# if what_street_we_on == 'on_flop':
#     x = TheFlop()
#     flop1,flop2, misdetect_flop = x.detect_flop_nums_and_suit()
#     print(f'flop1 looks like: {[card for card in flop1]}')
#     print(f'flop2 looks like: {[card for card in flop2]}')
#     breakpoint()
# elif what_street_we_on == 'on_turn':
#     x = TheFlop()
#     flop1,flop2, misdetect_flop = x.detect_flop_nums_and_suit()
#     print(f'flop1 looks like: {[card for card in flop1]}')
#     print(f'flop2 looks like: {[card for card in flop2]}')
#
#     y = TheTurn()
#     turn1,turn2, misdetect_flop = y.detect_turn_nums_and_suit()
#     print(f'turn1 looks like: {turn1}')
#     print(f'turn1 looks like: {turn2}')
#
# elif what_street_we_on == 'on_river':
#     x = TheFlop()
#     flop1,flop2, misdetect_flop = x.detect_flop_nums_and_suit()
#     print(f'flop1 looks like: {[card for card in flop1]}')
#     print(f'flop2 looks like: {[card for card in flop2]}')
#
#     y = TheTurn()
#     turn1,turn2, misdetect_flop = y.detect_turn_nums_and_suit()
#     print(f'turn1 looks like: {turn1}')
#     print(f'turn1 looks like: {turn2}')
#
#     z = TheRiver()
#     river1,river2, misdetect_flop = z.detect_river_nums_and_suit()
#     print(f'river1 looks like: {river1}')
#     print(f'river2 looks like: {river2}')
#
# from poker_bot_final.all_steps_with_coordinates_laptop_only.step_9_plaque_detection.plaque_detection import get_plaques
# player_plaques = get_plaques(1)
# print(f'player_plaques looks like {player_plaques}')
#
#
# # Test my_position detection
# from poker_bot_final.get_static_info_pre_flop import MyPositionClass
# MPC = MyPositionClass()
# print(MPC.take_ss_and_determine_position())
#
