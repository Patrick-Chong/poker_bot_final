from all_the_steps_with_coordinates.step_2_my_hand.is_my_hand_folded import check_if_my_cards_are_live
from all_the_steps_with_coordinates.step_3_stack_sizes.my_stack import get_stack_sizes
from all_the_steps_with_coordinates.step_6_number_of_players_in_pot.num_of_players_in_pot import PlayersLeftInPot
from all_the_steps_with_coordinates.step_4_flop_turn_river.flop_turn_river import FlopTurnRiver
from all_the_steps_with_coordinates.step_5_how_muchbet_and_in_pot.pot_size_and_action_behind import PotSizeAndActionBehindMe
from all_the_steps_with_coordinates.step_7_detect_whos_turn_to_act.whos_turn_to_act import IsItMyTurnToAct
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_pre_flop import RunPreFlop, ShouldWePlayThisPreFlopHand
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_flop import AnalyseMyHandOnFlop, AnalyseFlopDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_turn import AnalyseMyHandOnTurn, AnalyseTurnDecision
from analyse_my_hand_on_flop_turn_river.analyse_my_hand_on_river import AnalyseMyHandOnRiver, AnalyseRiverDecision
from CLICKING import click_fold_call_bet
from exploit import possible_exploit
from get_static_info_pre_flop import RunFirstOneTime
from flop_turn_river_cards import TheFlop, TheTurn, TheRiver

ftr = FlopTurnRiver()
plip = PlayersLeftInPot()
rfot = RunFirstOneTime()
is_it_my_turn_to_act = IsItMyTurnToAct()
import time
import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


def go_to_the_right_street(action, street_we_are_on, extra_information, my_hand_rating_on_board1, my_hand_rating_on_board2,
						   flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards):

	if street_we_are_on == 'pre_flop_play':
		print('Running analysis pre_flop to see what action to take')
		logger.info('Running analysis pre_flop to see what action to take')
		does_my_hand_meet_5k_strat = my_hand_rating_on_board1
		extra_pre_flop_hands_to_play = my_hand_rating_on_board2
		action, extra_information = run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)

	elif street_we_are_on == 'on_flop':
		print('Running analysis on_flop to see what action to take')
		logger.info('Running analysis on_flop to see what action to take')
		action, extra_information = run_this_on_the_flop_app_dot_py(action, extra_information, my_hand_rating_on_board1, my_hand_rating_on_board2,
																	flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)
	elif street_we_are_on == 'on_turn':
		print('Running analysis on_turn to see what action to take')
		logger.info('Running analysis on_turn to see what action to take')
		action, extra_information = run_this_on_the_turn_app_dot_py(action, extra_information, my_hand_rating_on_board1, my_hand_rating_on_board2,
																	flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)
	elif street_we_are_on == 'on_river':
		print('Running analysis on_river to see what action to take')
		logger.info('Running analysis on_river to see what action to take')
		action, extra_information = run_this_on_the_river_app_dot_py(action, extra_information, my_hand_rating_on_board1, my_hand_rating_on_board2,
																	 flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)

	print(f'my action on {street_we_are_on} is {action}')
	return action, extra_information


def run_this_on_pre_flop_app_dot_py(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
	plip = PlayersLeftInPot()
	fold_tracker = plip.detect_if_cards_in_hand(my_position)
	stack_tracker = get_stack_sizes(my_position, fold_tracker)  # Set stack to 0 if someone folded; make this the universal way to check
	RPF = RunPreFlop(my_position, num_list, suit_list, big_blind, stack_tracker)
	action_pre_flop, extra_information = RPF.pre_flop_action(does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play)
	click_fold_call_bet(action_pre_flop)
	extra_information['my_pre_flop_action'] = action_pre_flop
	return action_pre_flop, extra_information


def run_this_on_the_flop_app_dot_py(action, extra_information, my_hand_rating_on_flop1, my_hand_rating_on_flop2,
									flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards):
	fold_tracker = plip.detect_if_cards_in_hand(my_position)
	stack_tracker = get_stack_sizes(my_position, fold_tracker)  # Set stack to 0 if someone folded; make this the universal way to check

	PSABM = PotSizeAndActionBehindMe(my_position, fold_tracker, stack_tracker)
	pot_size = PSABM.pot_size()
	guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
	if guy_to_right_bet_size:
		print(f'######DETECTED A BET ON FLOP, guy_to_right_bet_size looks like: {guy_to_right_bet_size}#######')
	how_much_can_i_bet_or_raise_to = PSABM.how_much_can_i_raise_to(guy_to_right_bet_size, pot_size)
	SPR_tracker = PSABM.calculate_SPR(how_much_can_i_bet_or_raise_to)
	positions_of_players_to_act_ahead_of_me = PSABM.are_there_players_to_act_ahead_of_me(guy_to_right_bet_size, pot_size)
	# possible_exploit_f = possible_exploit(guy_to_right_bet_size, stack_tracker, my_position, positions_of_players_to_act_ahead_of_me, flop_turn_river_cards_board_1,
	# 									flop_turn_river_cards_board_2, my_hand_rating_on_flop1, my_hand_rating_on_flop2, 'on_flop', pot_size, num_list, details_about_current_boards)
	possible_exploit_f = 'not exploiting for now - get bot to run 100% perfectly first'
	print(f'pot_size on_flop is: {pot_size}')
	print(f'#####stack_tracker on_flop looks like: {stack_tracker}')
	print(f'guy_to_right_bet_size on_flop is: {guy_to_right_bet_size}')
	print(f'how_much_can_i_bet_or_raise_to on_flop is: {how_much_can_i_bet_or_raise_to}')
	print(f'SPR_tracker on_flop is: {SPR_tracker}')
	print(f'number of players ahead of me to act on_flop is: {positions_of_players_to_act_ahead_of_me}')
	logger.info(f'pot_size on_flop is: {pot_size}')
	logger.info(f'guy_to_right_bet_size on_flop is: {guy_to_right_bet_size}')
	logger.info(f'how_much_can_i_bet_or_raise_to on_flop is: {how_much_can_i_bet_or_raise_to}')
	logger.info(f'SPR_tracker on_flop is: {SPR_tracker}')
	logger.info(f'positions_of_players_to_act_ahead_of_me on_flop is: {positions_of_players_to_act_ahead_of_me}')

	AFD = AnalyseFlopDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
							  positions_of_players_to_act_ahead_of_me, pot_size,
							  my_position, num_list, suit_list, big_blind)
	# if possible_exploit_f:
	# 	action_on_flop = 'BET'
	# else:
	action_on_flop, extra_information = AFD.analyse_action_on_flop(my_hand_rating_on_flop1, my_hand_rating_on_flop2, possible_exploit_f, action, extra_information)
	click_fold_call_bet(action_on_flop)
	extra_information['my_on_flop_action'] = action_on_flop
	return action_on_flop, extra_information


def run_this_on_the_turn_app_dot_py(action_on_flop, extra_information, my_hand_rating_on_turn1, my_hand_rating_on_turn2,
									flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards):
	fold_tracker = plip.detect_if_cards_in_hand(my_position)
	stack_tracker = get_stack_sizes(my_position, fold_tracker)  # Set stack to 0 if someone folded; make this the universal way to check

	PSABM = PotSizeAndActionBehindMe(my_position, fold_tracker, stack_tracker)
	pot_size = PSABM.pot_size()
	guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
	how_much_can_i_bet_or_raise_to = PSABM.how_much_can_i_raise_to(guy_to_right_bet_size, pot_size)
	SPR_tracker = PSABM.calculate_SPR(how_much_can_i_bet_or_raise_to)
	positions_of_players_to_act_ahead_of_me = PSABM.are_there_players_to_act_ahead_of_me(guy_to_right_bet_size, pot_size)
	print(f'pot_size on_turn is: {pot_size}')
	print(f'guy_to_right_bet_size on_turn is: {guy_to_right_bet_size}')
	print(f'how_much_can_i_bet_or_raise_to on_turn is: {how_much_can_i_bet_or_raise_to}')
	print(f'SPR_tracker on_turn is: {SPR_tracker}')
	print(f'number of players ahead of me to act on_turn is: {positions_of_players_to_act_ahead_of_me}')
	logger.info(f'pot_size on_turn is: {pot_size}')
	logger.info(f'guy_to_right_bet_size on_turn is: {guy_to_right_bet_size}')
	logger.info(f'how_much_can_i_bet_or_raise_to on_turn is: {how_much_can_i_bet_or_raise_to}')
	logger.info(f'SPR_tracker on_turn is: {SPR_tracker}')
	logger.info(f'positions_of_players_to_act_ahead_of_me on_turn is: {positions_of_players_to_act_ahead_of_me}')

	ATD = AnalyseTurnDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
                              positions_of_players_to_act_ahead_of_me, pot_size,
                              my_position, num_list, suit_list, big_blind)

	# Do not remove below lines, this covers the scenario, where it was bet or raised after I acted, so we need
	# to go into my hand analysis again, and so I set my action (action_on_turn) to None and re-analyse my hand given the action
	action_on_turn = None
	if ftr.determine_on_what_street() == 'on_turn':
		action_on_turn = ATD.analyse_action_on_turn(my_hand_rating_on_turn1, my_hand_rating_on_turn2, extra_information)
	# Can remove this later, for now leave it because it broke before where action_on_turn is None here, which I
	# can't see how it is possible
	if not action_on_turn:
		print('action_on_turn is None when it should not be and I cannot see how it is here')
		breakpoint()

	click_fold_call_bet(action_on_turn)
	extra_information['my_on_turn_action'] = action_on_turn
	return action_on_turn, extra_information


def run_this_on_the_river_app_dot_py(action_on_turn, extra_information, river1, river2, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards):

	fold_tracker = plip.detect_if_cards_in_hand(my_position)
	stack_tracker = get_stack_sizes(my_position, fold_tracker)  # Set stack to 0 if someone folded; make this the universal way to check

	PSABM = PotSizeAndActionBehindMe(my_position, fold_tracker, stack_tracker)
	pot_size = PSABM.pot_size()
	guy_to_right_bet_size = PSABM.scan_call_button_to_see_bet_amount(pot_size)
	how_much_can_i_bet_or_raise_to = PSABM.how_much_can_i_raise_to(guy_to_right_bet_size, pot_size)
	SPR_tracker = PSABM.calculate_SPR(how_much_can_i_bet_or_raise_to)
	positions_of_players_to_act_ahead_of_me = PSABM.are_there_players_to_act_ahead_of_me(guy_to_right_bet_size, pot_size)
	print(f'pot_size on_river is: {pot_size}')
	print(f'guy_to_right_bet_size on_river is: {guy_to_right_bet_size}')
	print(f'how_much_can_i_bet_or_raise_to on_river is: {how_much_can_i_bet_or_raise_to}')
	print(f'SPR_tracker on_river is: {SPR_tracker}')
	print(f'number of players ahead of me to act on_river is: {positions_of_players_to_act_ahead_of_me}')
	logger.info(f'pot_size on_river is: {pot_size}')
	logger.info(f'guy_to_right_bet_size on_river is: {guy_to_right_bet_size}')
	logger.info(f'how_much_can_i_bet_or_raise_to on_river is: {how_much_can_i_bet_or_raise_to}')
	logger.info(f'SPR_tracker on_river is: {SPR_tracker}')
	logger.info(f'positions_of_players_to_act_ahead_of_me on_river is: {positions_of_players_to_act_ahead_of_me}')

	ARD = AnalyseRiverDecision(stack_tracker, SPR_tracker, guy_to_right_bet_size,
							 positions_of_players_to_act_ahead_of_me,
							 pot_size, num_list, suit_list, river1, river2)

	action_on_river = None
	if ftr.determine_on_what_street() == 'on_river':
		action_on_river = ARD.analyse_my_hand_against_river(action_on_turn, extra_information)
	click_fold_call_bet(action_on_river)
	extra_information['my_on_river_action'] = action_on_river
	return action_on_river, extra_information


def fill_my_hand_rating_on_flop_turn(streets_completed):
	"""
	Fill my hand rating before it is my turn to act - I only need to know what is on the flop, turn or river
	to fill this in.
	"""
	my_hand_rating_on_board1, my_hand_rating_on_board2 = None, None
	flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = None, None
	details_about_current_boards = None

	street_we_are_on = ftr.determine_on_what_street()
	streets_completed[street_we_are_on] = True
	print(f'marking street as complete, streets completed looks like: {streets_completed}')

	print(f'Filling in my hand_rating strength on street {street_we_are_on}')

	if street_we_are_on == 'pre_flop_play':
		SWPTPFH = ShouldWePlayThisPreFlopHand(my_position, num_list, suit_list)
		my_hand_rating_on_board1 = SWPTPFH.does_my_hand_meet_5k_strat()
		my_hand_rating_on_board2 = SWPTPFH.extra_pre_flop_hands_to_play()
		if not my_hand_rating_on_board1 and not my_hand_rating_on_board2:
			print('5k strat nor extra hand qualified will check fold this pre_flop hand')

	if street_we_are_on == 'on_flop':
		TF = TheFlop()
		flop1, flop2 = TF.organise_flop()
		AMHOF = AnalyseMyHandOnFlop(num_list, suit_list, flop1, flop2)
		my_hand_rating_on_board1, my_hand_rating_on_board2 = AMHOF.my_hand_ratings_on_both_flops()
		flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = flop1, flop2
		print(f'flop1 looks like: {flop_turn_river_cards_board_1}')
		print(f'flop2 looks like: {flop_turn_river_cards_board_2}')
		logger.info(f'flop1 looks like: {flop_turn_river_cards_board_1}')
		logger.info(f'flop2 looks like: {flop_turn_river_cards_board_2}')

		details_about_current_boards = AMHOF
	elif street_we_are_on == 'on_turn':
		TT = TheTurn()
		turn1, turn2 = TT.organise_turn()
		AMHOT = AnalyseMyHandOnTurn(num_list, suit_list, turn1, turn2)
		my_hand_rating_on_board1, my_hand_rating_on_board2 = AMHOT.my_hand_ratings_on_both_turns()  # holds the maximum hand_rating on turn1 and turn2
		flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = turn1, turn2
		print(f'turn1 looks like: {flop_turn_river_cards_board_1}')
		print(f'turn2 looks like: {flop_turn_river_cards_board_2}')
		logger.info(f'turn1 looks like: {flop_turn_river_cards_board_1}')
		logger.info(f'turn2 looks like: {flop_turn_river_cards_board_2}')
		details_about_current_boards = AMHOT

	elif street_we_are_on == 'on_river':
		TR = TheRiver()
		river1, river2 = TR.organise_river()
		flop_turn_river_cards_board_1, flop_turn_river_cards_board_2 = river1, river2
		print(f'river1 looks like: {river1}')
		print(f'river2 looks like: {river2}')
		logger.info(f'river1 looks like: {river1}')
		logger.info(f'river2 looks like: {river2}')
		AMHOR = AnalyseMyHandOnRiver(num_list, suit_list, river1, river2)
		details_about_current_boards = AMHOR

	return my_hand_rating_on_board1, my_hand_rating_on_board2, flop_turn_river_cards_board_1, \
		   flop_turn_river_cards_board_2, details_about_current_boards, street_we_are_on, streets_completed


def need_to_act_in_the_same_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_on_board1,
							  my_hand_rating_on_board2, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards):
	"""
	This function covers the case where we are in the same street twice or more, and only
	moves on to the next street once the current one is complete.
	This can happen if people behind me bet or raise, and it is my turn agian to act on the same street
	that I have already acted on before.
	"""
	while streets_completed[street_we_are_on]:
		if is_it_my_turn_to_act.is_it_my_turn_to_act():
			street_we_are_on = ftr.determine_on_what_street()
			if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
				print(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
				break
			# if it is my turn to act, it means I acted and someone bet or raised ahead of me, so it is my turn again.
			action, extra_information = go_to_the_right_street(action, street_we_are_on, extra_information,
															   my_hand_rating_on_board1, my_hand_rating_on_board2,
															   flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)
			if action == 'FOLD':
				print('#####FOLDing my hand, and breaking out of current while loop############')
				click_fold_call_bet('FOLD')
				break
			street_we_are_on = ftr.determine_on_what_street()
			if not streets_completed[street_we_are_on]:
				break
		street_we_are_on = ftr.determine_on_what_street()
		if not streets_completed[street_we_are_on]:
			print(f'new street detected, breaking out of current street, streets_completed looks like: {streets_completed}')
			break
	return action


def check_pre_flop_edge_case():
	"""
	There is an edge case pre_flop, or rather two edge cases, where if I am in the big blind
	and everyone folds and we are in the next hand, my bot doesn't detect this correctly and will
	use the previous hand's detection to play - which we want to avoid.
	Secondly, it I raise pre_flop and everyone folds, this is also not detected by the bot,
	since I use previous streets to detect if we are in the new hand, and there is no previous
	street before pre_flop!

	Solution: All I need to do I believe is to check that if 1) I am pre_flop 2) my_turn_to_act,
	then check something easy, like the button position.
	If it is the same, then proceed, but if it is different, break out of current hand!
	"""
	if my_pos_in_current_hand != rfot.take_ss_and_determine_position():
		return True
	print('pre_flop edge case checked and it is NOT an edge case')
	return False


def run_new_hand():
	# Our hand should be live here
	extra_information = dict()
	streets_completed = {'pre_flop_play': False, 'on_flop': False, 'on_turn': False, 'on_river': False}
	my_hand_rating_on_board1, my_hand_rating_on_board2 = None, None
	flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards = None, None, None

	while True:
		# For each hand, we are inside this while loop and DO NOT break out of it until end of hand
		# We move from one street to the next inside this while loop and do not break out of it
		action = None
		street_we_are_on = ftr.determine_on_what_street()

		# we have acted in current street before, and may need to act again
		if streets_completed[street_we_are_on]:
			while streets_completed[street_we_are_on]:
				if is_it_my_turn_to_act.is_it_my_turn_to_act() and streets_completed[street_we_are_on]:
					if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
						break
					action = need_to_act_in_the_same_street(streets_completed, street_we_are_on, action, extra_information, my_hand_rating_on_board1,
								  my_hand_rating_on_board2, flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)

				street_we_are_on = ftr.determine_on_what_street()
				if not streets_completed[street_we_are_on]:
					break
			# need to check if we are in a previous street to the latest one seen.
			# If so, it means we are in a new hand so break out of main while loop.
			# We should also not be on a street that has been seen! - because if we are
			# we should have been in the above while loop
			street_we_are_on = ftr.determine_on_what_street()
			if [street_to_num_mapper[street] for street in street_to_num_mapper if streets_completed[street]]:
				if street_to_num_mapper[street_we_are_on] <= max([street_to_num_mapper[street] for street in street_to_num_mapper if streets_completed[street]]):
					print(f'seen street, streets_completed looks like: {streets_completed}')
					print(f'current street we are on is: {street_we_are_on}')
					break
			print(f'street detected is: {[street_to_num_mapper[street] for street in street_to_num_mapper if streets_completed[street]]}')

		if action == 'FOLD':
			print('#############FOLDing my hand, and breaking out of current while loop###########')
			click_fold_call_bet('FOLD')
			break

		# Fill in strength of my hand on each street
		my_hand_rating_on_board1, my_hand_rating_on_board2, flop_turn_river_cards_board_1, \
		flop_turn_river_cards_board_2, details_about_current_boards, street_we_are_on, \
		streets_completed = fill_my_hand_rating_on_flop_turn(streets_completed)
		print(f'finished filling in my hand rating on street: {street_we_are_on}, waiting for my turn to act.')

		while not is_it_my_turn_to_act.is_it_my_turn_to_act():
			time.sleep(2)
		street_we_are_on = ftr.determine_on_what_street()
		if street_we_are_on == 'pre_flop' and check_pre_flop_edge_case():
			break
		action, extra_information = go_to_the_right_street(action, street_we_are_on, extra_information,
														   my_hand_rating_on_board1, my_hand_rating_on_board2,
														   flop_turn_river_cards_board_1, flop_turn_river_cards_board_2, details_about_current_boards)
		if action == 'FOLD':
			print('####################FOLDing my hand, and breaking out of current while loop###########################')
			click_fold_call_bet('FOLD')
			break

	print('############end of hand detected, moving to new hand##############')
	logger.info('#########end of hand detected, moving to new hand#############')
	return


street_to_num_mapper = {
	'pre_flop_play': 0,
	'on_flop': 1,
	'on_turn': 2,
	'on_river': 3,
}

def generate_print_and_log_static_info():
	# generate static information
	my_position = rfot.take_ss_and_determine_position()
	num_suit_list_generator = rfot.run_num_list_suit_list(1)  # insert table number - can be 1 to 4
	num_list = num_suit_list_generator[0]
	suit_list = num_suit_list_generator[1]
	big_blind = 1
	# big_blind = rfot.determine_table_blinds()  # it's hard coded to 0.6 because blinds coordinates is different or bomb pot and non bomb pot
	print(f'my_position:{my_position}')
	print(f'num_list:{num_list}')
	print(f'suit_list:{suit_list}')
	print(f'big_blind:{big_blind}')
	logger.info(f"my_position is: {my_position}")
	logger.info(f"num_list is: {num_list}")
	logger.info(f"suit_list is: {suit_list}")
	logger.info(f"big_blind is: {big_blind}")
	# my_position_seen used to determine pre_flop edge case - see above for more details
	my_pos_in_current_hand = my_position

	return my_position, num_list, suit_list, big_blind, my_pos_in_current_hand


while True:
	if check_if_my_cards_are_live():
		print('#################### NOW STARTING A NEW HAND ###############')
		my_position, num_list, suit_list, big_blind, my_pos_in_current_hand = generate_print_and_log_static_info()
		if ftr.determine_on_what_street() in ('pre_flop_play', 'on_flop'):  # on_flop in case it is bomb pot
			run_new_hand()
		else:
			print('Looks like we started running bot on turn or river, folding and moving to next hand')
			while ftr.determine_on_what_street() not in ('pre_flop_play', 'on_flop'):
				time.sleep(2)
				if is_it_my_turn_to_act.is_it_my_turn_to_act():
					click_fold_call_bet('FOLD')  # Folding current hand to move to next hand
	else:
		# print('sleeping for 2 second, my hand is not live')
		time.sleep(2)



# BELOW IS TO HELP TRACK TIMING OF FUNCTIONS
# start_time = time.time()
# end_time = time.time()
# print(f'RPF above and pre_flop_action takes {round(end_time-start_time)}, "seconds")')
