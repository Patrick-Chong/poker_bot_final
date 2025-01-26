from collections import Counter
import logging
import itertools
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


class FillMyHandOnTurn:

    def __init__(self, num_list, suit_list, turn1, turn2):

        self.num_list = num_list
        self.suit_list = suit_list

        self.turn1 = turn1
        self.turn2 = turn2
        self.turn1_nums = [card[0] for card in turn1]
        self.turn2_nums = [card[0] for card in turn2]

        # Check what is available to hit on the turn
        # Did board pair
        self.did_board_pair_on_turn_generator = self.did_board_pair_on_turn()
        self.did_board_pair_on_turn1 = self.did_board_pair_on_turn_generator[0]
        self.board_pair_top_card_turn1 = self.did_board_pair_on_turn_generator[1]
        self.did_board_pair_on_turn2 = self.did_board_pair_on_turn_generator[2]
        self.board_pair_top_card_turn2 = self.did_board_pair_on_turn_generator[3]

        # Did flush complete
        self.flush_complete_on_turn = self.flush_completed_on_turn()
        self.did_flush_completed_on_turn1 = self.flush_complete_on_turn[0]
        self.nut_flush_nums_turn1 = self.flush_complete_on_turn[1]
        self.nut_flush_suit_turn1 = self.flush_complete_on_turn[2]
        self.did_flush_completed_on_turn2 = self.flush_complete_on_turn[3]
        self.nut_flush_nums_turn2 = self.flush_complete_on_turn[4]
        self.nut_flush_suit_turn2 = self.flush_complete_on_turn[5]
        self.second_nut_flush_nums_turn1 = self.flush_complete_on_turn[6]
        self.second_nut_flush_nums_turn2 = self.flush_complete_on_turn[7]

        # Did straight complete
        self.any_straight_completed_on_turn_generator = FillMyHandOnTurn.any_straight_completed_on_turn(self.turn1)
        self.did_straight_complete_on_turn1 = self.any_straight_completed_on_turn_generator[0]
        self.two_card_combi_completing_straight_on_turn1 = self.any_straight_completed_on_turn_generator[1]
        self.any_straight_completed_on_turn_generator = FillMyHandOnTurn.any_straight_completed_on_turn(self.turn2)
        self.did_straight_complete_on_turn2 = self.any_straight_completed_on_turn_generator[0]
        self.two_card_combi_completing_straight_on_turn2 = self.any_straight_completed_on_turn_generator[1]
        self.two_cards_completing_AKQJ10_straight_turn_generator = self.two_cards_completing_AKQJ10_straight_turn()
        self.two_cards_completing_AKQJ10_straight_turn1 = self.two_cards_completing_AKQJ10_straight_turn_generator[0]
        self.two_cards_completing_AKQJ10_straight_turn2 = self.two_cards_completing_AKQJ10_straight_turn_generator[1]

        # Any flush draws on turn
        self.flush_draw_on_turn_generator = self.any_flush_draw_on_turn()
        self.is_flush_draw_on_turn1 = self.flush_draw_on_turn_generator[0]
        # list_of_nut_flush_draw_num.. looks like [[The nut flush draw num, The nut flush draw suit], [..] ]
        self.list_of_nut_flush_draw_num_suit_on_turn1 = self.flush_draw_on_turn_generator[1]
        self.is_flush_draw_on_turn2 = self.flush_draw_on_turn_generator[2]
        self.list_of_nut_flush_draw_num_suit_on_turn2 = self.flush_draw_on_turn_generator[3]

        # Any wrap draws on turn
        self.wrap_draw_on_turn_generator = self.any_wrap_draw_on_turn(self.turn1)
        self.is_wrap_draw_on_turn1 = self.wrap_draw_on_turn_generator[0]
        self.list_of_all_three_card_wrap_combi_turn1 = self.wrap_draw_on_turn_generator[1]
        self.wrap_draw_on_turn_generator = self.any_wrap_draw_on_turn(self.turn2)
        self.is_wrap_draw_on_turn2 = self.wrap_draw_on_turn_generator[0]
        self.list_of_all_three_card_wrap_combi_turn2 = self.wrap_draw_on_turn_generator[1]
        # Is straight flush possible on turn, or rather all two card straight flush combis
        # e.g. [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        self.two_card_straight_flush_on_turn_combis = self.two_card_straight_flush_combis_on_turn_generator()

        # Any straight draw on turn
        self.two_card_straight_draw_combis_on_turn_gen = self.two_card_straight_draw_combis_on_turn()
        self.two_card_straight_draw_combis_on_turn1 = self.two_card_straight_draw_combis_on_turn_gen[0]
        self.two_card_straight_draw_combis_on_turn2 = self.two_card_straight_draw_combis_on_turn_gen[1]




        """ ##################    HELPER FUNCTIONS ONLY     ##############"""
        # SET helper function
        self.set_on_turn_gen = self.set_on_turn()
        self.turned_top_set_turn1 = self.set_on_turn_gen[0]
        self.turned_top_set_turn2 = self.set_on_turn_gen[1]
        self.turned_some_set_turn1 = self.set_on_turn_gen[2]  # N.B. includes top set as well
        self.turned_some_set_turn2 = self.set_on_turn_gen[3]

        # Check if any sets in my hand
        self.is_any_set_my_hand_turn_generator = self.is_any_set_my_hand_turn()
        self.is_top_set_in_my_hand_turn1 = self.is_any_set_my_hand_turn_generator[0]
        self.is_top_set_in_my_hand_turn2 = self.is_any_set_my_hand_turn_generator[1]
        self.is_any_set_in_my_hand_turn1 = self.is_any_set_my_hand_turn_generator[2]
        self.is_any_set_in_my_hand_turn2 = self.is_any_set_my_hand_turn_generator[3]

        # any flush;
        self.did_i_turn_any_flush_gen = self.did_i_turn_any_flush()
        self.turned_some_flush_turn1 = self.did_i_turn_any_flush_gen[1]
        self.turned_some_flush_turn2 = self.did_i_turn_any_flush_gen[3]
        self.turned_second_nut_flush_turn1 = self.did_i_turn_any_flush_gen[4]
        self.turned_second_nut_flush_turn2 = self.did_i_turn_any_flush_gen[5]

        # any made straight;
        self.turned_second_nut_straight_turn_gen = self.turned_second_nut_straight_turn()
        self.turned_second_nut_straight_turn1 = self.turned_second_nut_straight_turn_gen[0]
        self.turned_second_nut_straight_turn2 = self.turned_second_nut_straight_turn_gen[1]
        self.did_i_turn_any_straight_gen = self.did_i_turn_any_straight()
        self.turned_some_straight_turn1 = self.did_i_turn_any_straight_gen[1]
        self.turned_some_straight_turn2 = self.did_i_turn_any_straight_gen[3]

        # Check if I have two pair on the turn
        self.any_two_pair_on_turn_generator = self.any_two_pair_on_turn()
        self.any_two_pair_in_my_hand_turn1 = self.any_two_pair_on_turn_generator[0]
        self.any_two_pair_in_my_hand_turn2 = self.any_two_pair_on_turn_generator[1]
        self.any_two_pair_with_A_K_top_pair_turn1 = self.any_two_pair_on_turn_generator[2]
        self.any_two_pair_with_A_K_top_pair_turn2 = self.any_two_pair_on_turn_generator[3]

        # top two pair helper
        self.top_two_pair_generator = self.top_two_pair_or_two_pair_with_top_pair()
        self.turned_top_two_pair_turn1 = self.top_two_pair_generator[0]
        self.turned_top_two_pair_turn2 = self.top_two_pair_generator[1]
        self.turned_two_pair_with_top_pair_turn1 = self.top_two_pair_generator[2]
        self.turned_two_pair_with_top_pair_turn2 = self.top_two_pair_generator[3]

        # Check if I have the nut AKQJ10 straight
        self.AKQJ10_nut_straight_in_my_hand_turn_generator = self.AKQJ10_nut_straight_in_my_hand_turn()
        self.AKQJ10_nut_straight_in_my_hand_turn1 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[0]
        self.AKQJ10_nut_straight_in_my_hand_turn2 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[1]

        # helpers for DRAWS
        # flush draw
        self.turned_flush_draw_on_turn_gen = self.turned_flush_draw_on_turn()
        self.turned_nut_flush_draw_on_turn1 = self.turned_flush_draw_on_turn_gen[0]
        self.turned_nut_flush_draw_on_turn2 = self.turned_flush_draw_on_turn_gen[1]
        self.turned_some_flush_draw_on_turn1 = self.turned_flush_draw_on_turn_gen[2]
        self.turned_some_flush_draw_on_turn2 = self.turned_flush_draw_on_turn_gen[3]

        # top set nothing completed
        self.top_set_no_made_straight_or_flush_turn_gen = self.top_set_no_made_straight_or_flush_turn()
        self.turned_top_set_nothing_completed_turn1 = self.top_set_no_made_straight_or_flush_turn_gen[0]
        self.turned_top_set_nothing_completed_turn2 = self.top_set_no_made_straight_or_flush_turn_gen[2]

        # nothing completed on turn1 and/or turn2
        self.nothing_completed_turn1 = True if (not self.did_board_pair_on_turn1 and not self.did_straight_complete_on_turn1 and not self.did_flush_completed_on_turn1) else False
        self.nothing_completed_turn2 = True if (not self.did_board_pair_on_turn2 and not self.did_straight_complete_on_turn2 and not self.did_flush_completed_on_turn2) else False

        # ----------------------------------------------------------------------
        # Fill in what I hit on the turn;

        # SHARED NUTS
        # 1) nut straight
        self.turned_nut_straight_turn1 = self.did_i_turn_any_straight_gen[0]
        self.turned_nut_straight_turn2 = self.did_i_turn_any_straight_gen[2]

        # Don't move the below, it uses the two attributes directly above
        self.turned_straight_draw_turn_gen = self.turned_straight_draw_turn()
        self.turned_nut_straight_draw_turn1 = self.turned_straight_draw_turn_gen[0]
        self.turned_nut_straight_draw_turn2 = self.turned_straight_draw_turn_gen[1]
        self.turned_any_straight_draw_turn1 = self.turned_straight_draw_turn_gen[2]
        self.turned_any_straight_draw_turn2 = self.turned_straight_draw_turn_gen[3]

        # WEAKER DRAW (flush OR straight draw)    - REMINDER: THIS NEEDS TO BE FIRST BECAUSE OTHER FUNCTIONS CALL ON THESE FUNCTIONS
        # 1) any wrap
        # 2) open-ended straight draw (TO BE ADDED)
        # 3) set with something completed

        self.nut_wrap_or_any_wrap_in_my_hand_turn_generator = self.nut_wrap_or_any_wrap_in_my_hand_turn()
        # any wrap includes the nut wrap below
        self.turned_nut_wrap_draw_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[0]
        self.turned_nut_wrap_draw_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[1]
        self.turned_some_wrap_draw_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[2]
        self.turned_some_wrap_draw_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[3]

        self.turned_set_with_something_completed_gen = self.turned_set_with_something_completed()
        # some set includes top set below
        self.turned_top_set_with_something_completed_turn1 = self.turned_set_with_something_completed_gen[0]
        self.turned_some_set_with_something_completed_turn1 = self.turned_set_with_something_completed_gen[1]
        self.turned_top_set_with_something_completed_turn2 = self.turned_set_with_something_completed_gen[2]
        self.turned_some_set_with_something_completed_turn2 = self.turned_set_with_something_completed_gen[3]

        # STRONGER DRAW (flush & straight draw)
        # 1) nut flush draw any set
        # 2) nut flush draw top two pair
        # 3) nut wrap any set
        # 4) nut wrap top two pair
        # 5) nut flush + any wrap
        # 6) nut flush draw + any set
        # 7) nut flush draw + top two pair
        # 8) two nut flush draws on a single turn
        # 9) nut flush draw top set, straight completed
        # 9) any flush draw any wrap

        self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen = self.nut_flush_or_wrap_draw_with_set_or_two_pair()
        self.turned_nut_flush_draw_some_set_no_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[0]
        self.turned_nut_flush_draw_some_set_no_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[4]

        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[1]
        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[5]

        self.turned_nut_wrap_draw_some_set_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[2]
        self.turned_nut_wrap_draw_some_set_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[6]

        self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[3]
        self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[7]

        self.nut_flush_draw_any_wrap_gen = self.turned_nut_flush_draw_any_wrap()
        self.turned_nut_flush_draw_any_wrap_turn1 = self.nut_flush_draw_any_wrap_gen[0]
        self.turned_nut_flush_draw_any_wrap_turn2 = self.nut_flush_draw_any_wrap_gen[1]

        self.turned_nut_flush_draw_some_set_with_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[8]
        self.turned_nut_flush_draw_some_set_with_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[10]

        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[9]
        self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = self.nut_flush_or_wrap_draw_with_set_or_two_pair_gen[11]

        self.turned_top_set_some_flush_draw_turn_gen = self.turned_top_set_some_flush_draw_turn()
        self.turned_top_set_some_flush_draw_turn1 = self.turned_top_set_some_flush_draw_turn_gen[0]
        self.turned_top_set_some_flush_draw_turn2 = self.turned_top_set_some_flush_draw_turn_gen[1]

        # nut flush draw on both turns (different suits)
        self.nut_flush_draw_both_turns_different_suit_gen = self.nut_flush_draw_both_turns_different_suit()
        self.turned_nut_flush_draw_both_turns_different_suit_turn1 = self.nut_flush_draw_both_turns_different_suit_gen[0]
        self.turned_nut_flush_draw_both_turns_different_suit_turn2 = self.nut_flush_draw_both_turns_different_suit_gen[1]

        # nut flush draw with top set with straight completed
        self.nut_flush_draw_top_set_straight_completed_gen = self.nut_flush_draw_top_set_straight_completed()
        self.turned_nut_flush_draw_top_set_straight_completed_turn1 = self.nut_flush_draw_top_set_straight_completed_gen[0]
        self.turned_nut_flush_draw_top_set_straight_completed_turn2 = self.nut_flush_draw_top_set_straight_completed_gen[1]
        # nut flush draw with some set with straight completed
        self.top_set_some_flush_draw_straight_completed_gen = self.top_set_some_flush_draw_straight_completed()
        self.top_set_some_flush_draw_straight_completed_turn1 = self.top_set_some_flush_draw_straight_completed_gen[0]
        self.top_set_some_flush_draw_straight_completed_turn2 = self.top_set_some_flush_draw_straight_completed_gen[1]

        # any wrap any flush draw
        self.turned_any_wrap_and_any_flush_draw_gen = self.turned_any_wrap_and_any_flush_draw()
        self.turned_any_wrap_and_any_flush_gen_turn1 = self.turned_any_wrap_and_any_flush_draw_gen[0]
        self.turned_any_wrap_and_any_flush_gen_turn2 = self.turned_any_wrap_and_any_flush_draw_gen[1]
        

        # ABSOLUTE NUTS
        # 1) quads   2) overhouse    3) nut house (removed it from absolute nuts rating- creating its own rating)
        # 4) nut flush    5) straight flush
        self.turned_any_houses_on_turn_gen = self.turned_any_houses()
        self.turned_quads_turn1 = self.turned_any_houses_on_turn_gen[0]
        self.turned_quads_turn2 = self.turned_any_houses_on_turn_gen[8]

        self.turned_overhouse_turn1 = self.turned_any_houses_on_turn_gen[2]
        self.turned_overhouse_turn2 = self.turned_any_houses_on_turn_gen[10]

        self.turned_nut_house_turn1 = self.turned_any_houses_on_turn_gen[1]
        self.turned_nut_house_turn2 = self.turned_any_houses_on_turn_gen[9]

        self.turned_nut_flush_turn1 = self.did_i_turn_any_flush_gen[0]
        self.turned_nut_flush_turn2 = self.did_i_turn_any_flush_gen[2]

        self.straight_flush_on_turn_gen = self.is_straight_flush_on_turn()
        # creating these two for logging, otherwise dictionary cannot have two of same keys- bottom of this page!
        self.turned_straight_flush_on_turn1 = self.straight_flush_on_turn_gen[0]
        self.turned_straight_flush_on_turn2 = self.straight_flush_on_turn_gen[1]

        # STRONG BACKUP HAND
        # 1) set nothing completed
        # 2) two pair with top pair and flush draw
        # 3) two pair with top pair and straight draw
        # 3) trips
        self.turned_some_set_nothing_completed_turn1 = self.top_set_no_made_straight_or_flush_turn_gen[1]
        self.turned_some_set_nothing_completed_turn2 = self.top_set_no_made_straight_or_flush_turn_gen[3]
        
        self.turned_two_pair_with_top_pair_and_flush_draw_turn1 = True if self.turned_two_pair_with_top_pair_turn1 and self.turned_some_flush_draw_on_turn1 else False
        self.turned_two_pair_with_top_pair_and_flush_draw_turn2 = True if self.turned_two_pair_with_top_pair_turn2 and self.turned_some_flush_draw_on_turn2 else False
        self.turned_two_pair_with_top_pair_and_straight_draw_turn1 = True if self.turned_two_pair_with_top_pair_turn1 and self.turned_straight_flush_on_turn1 else False
        self.turned_two_pair_with_top_pair_and_straight_draw_turn2 = True if self.turned_two_pair_with_top_pair_turn2 and self.turned_straight_flush_on_turn2 else False

        # TO DO: wonder if I should make a check if I turned it and it wasn't there on flop
        # or if no one bet or I bet on flop; this would be much stronger.
        self.turned_trips_turn1 = self.turned_any_houses_on_turn_gen[6]
        self.turned_trips_turn2 = self.turned_any_houses_on_turn_gen[14]

        # MADE HAND POTENTIALLY DOMINATED
        # 1) house with overhouse avail
        # 2) underhouse
        # 3) second or third nut house
        # 4) Made weird straight on turn (to be added- see physical notes)
        self.turned_nut_house_with_overhouse_avail_turn1 = self.turned_any_houses_on_turn_gen[3]
        self.turned_nut_house_with_overhouse_avail_turn2 = self.turned_any_houses_on_turn_gen[11]

        self.turned_underhouse_turn1 = self.turned_any_houses_on_turn_gen[7]
        self.turned_underhouse_turn2 = self.turned_any_houses_on_turn_gen[15]

        self.turned_second_nut_house_turn1 = self.turned_any_houses_on_turn_gen[4]
        self.turned_second_nut_house_turn2 = self.turned_any_houses_on_turn_gen[12]

        self.turned_weak_house_turn1 = self.turned_any_houses_on_turn_gen[5]
        self.turned_weak_house_turn2 = self.turned_any_houses_on_turn_gen[13]

        # helper - don't move them up they rely on things above
        # any straight + flush draw (N.B. if you have wrap you have straight draw so no need to add wrap)
        self.turned_some_straight_and_flush_draw_turn1 = True if self.turned_some_flush_draw_on_turn1 and self.turned_any_straight_draw_turn1 else False
        self.turned_some_straight_and_flush_draw_turn2 = True if self.turned_some_flush_draw_on_turn2 and self.turned_any_straight_draw_turn2 else False

        # combo draw - delete? I can't see where I am using any of the below, but keep
        # for now in case I am, in AMHOT or something like that maybe.
        self.combo_draw_gen = self.combo_draw()
        self.turned_nut_flush_nut_wrap_turn1 = self.combo_draw_gen[0]
        self.turned_nut_flush_some_wrap_turn1 = self.combo_draw_gen[1]
        self.turned_nut_flush_nut_wrap_turn2 = self.combo_draw_gen[4]
        self.turned_nut_flush_some_wrap_turn2 = self.combo_draw_gen[5]
        self.turned_some_flush_nut_wrap_turn1 = self.combo_draw_gen[2]
        self.turned_some_flush_some_wrap_turn1 = self.combo_draw_gen[3]
        self.turned_some_flush_nut_wrap_turn2 = self.combo_draw_gen[6]
        self.turned_some_flush_some_wrap_turn2 = self.combo_draw_gen[7]
        self.turned_nut_flush_top_set_turn1 = self.combo_draw_gen[8]
        self.turned_nut_flush_some_set_turn1 = self.combo_draw_gen[9]
        self.turned_nut_flush_top_two_pair_turn1 = self.combo_draw_gen[10]
        self.turned_some_flush_top_two_pair_turn1 = self.combo_draw_gen[11]
        self.turned_nut_flush_top_set_turn2 = self.combo_draw_gen[12]
        self.turned_nut_flush_some_set_turn2 = self.combo_draw_gen[13]
        self.turned_nut_flush_top_two_pair_turn2 = self.combo_draw_gen[14]
        self.turned_some_flush_top_two_pair_turn2 = self.combo_draw_gen[15]

    def my_hand_ratings_on_both_turns(self):
        """
        List comprehension for nested dictionary;

        test = dict()

        test['layer_one'] = dict()

        test['layer_one']['l2_1'] = 'something'
        test['layer_one']['l2_2'] = 'something2'
        test['layer_one']['l2_3'] = 'something3'

        # for combi in test:
        # 	for combi2 in test[combi]:
        # 		breakpoint()

        x = [test[combi][combi2] for combi in test for combi2 in test[combi]]
        """
        hand_ratings_turn1_made = dict()
        hand_ratings_turn2_made = dict()
        hand_ratings_turn1_draw = dict()
        hand_ratings_turn2_draw = dict()

        hand_ratings_turn1_made['absolute_nuts'] = dict()
        hand_ratings_turn1_made['shared_nuts'] = dict()
        hand_ratings_turn1_made['strong_backup_hand'] = dict()
        hand_ratings_turn1_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_turn1_draw['stronger_draw'] = dict()
        hand_ratings_turn1_draw['weaker_draw'] = dict()

        hand_ratings_turn2_made['absolute_nuts'] = dict()
        hand_ratings_turn2_made['shared_nuts'] = dict()
        hand_ratings_turn2_made['strong_backup_hand'] = dict()
        hand_ratings_turn2_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_turn2_draw['stronger_draw'] = dict()
        hand_ratings_turn2_draw['weaker_draw'] = dict()

        # STRONGER DRAWS
        # flop1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_some_set_no_straight_compl_turn1'] = self.turned_nut_flush_draw_some_set_no_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_top_set_some_flush_draw_turn1'] = self.turned_top_set_some_flush_draw_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_wrap_draw_some_set_turn1'] = self.turned_nut_wrap_draw_some_set_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1'] = self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_any_wrap_turn1'] = self.turned_nut_flush_draw_any_wrap_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_some_set_with_straight_compl_turn1'] = self.turned_nut_flush_draw_some_set_with_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_both_turns_different_suit_turn1'] = self.turned_nut_flush_draw_both_turns_different_suit_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_nut_flush_draw_top_set_straight_completed_turn1'] = self.turned_nut_flush_draw_top_set_straight_completed_turn1
        hand_ratings_turn1_draw['stronger_draw']['turned_any_wrap_and_any_flush_gen_turn1'] = self.turned_any_wrap_and_any_flush_gen_turn1
        # flop2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_some_set_no_straight_compl_turn2'] = self.turned_nut_flush_draw_some_set_no_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_top_set_some_flush_draw_turn2'] = self.turned_top_set_some_flush_draw_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_wrap_draw_some_set_turn2'] = self.turned_nut_wrap_draw_some_set_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2'] = self.turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_any_wrap_turn2'] = self.turned_nut_flush_draw_any_wrap_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_some_set_with_straight_compl_turn2'] = self.turned_nut_flush_draw_some_set_with_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2'] = self.turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_both_turns_different_suit_turn2'] = self.turned_nut_flush_draw_both_turns_different_suit_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_nut_flush_draw_top_set_straight_completed_turn2'] = self.turned_nut_flush_draw_top_set_straight_completed_turn2
        hand_ratings_turn2_draw['stronger_draw']['turned_any_wrap_and_any_flush_gen_turn2'] = self.turned_any_wrap_and_any_flush_gen_turn2

        # WEAKER DRAWS
        # flop1
        hand_ratings_turn1_draw['weaker_draw']['turned_nut_wrap_draw_turn1'] = self.turned_nut_wrap_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_wrap_draw_turn1'] = self.turned_some_wrap_draw_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_top_set_with_something_completed_turn1'] = self.turned_top_set_with_something_completed_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_set_with_something_completed_turn1'] = self.turned_some_set_with_something_completed_turn1
        hand_ratings_turn1_draw['weaker_draw']['turned_some_straight_and_flush_draw_turn1'] = self.turned_some_straight_and_flush_draw_turn1

        # flop2
        hand_ratings_turn2_draw['weaker_draw']['turned_nut_wrap_draw_turn2'] = self.turned_nut_wrap_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_wrap_draw_turn2'] = self.turned_some_wrap_draw_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_top_set_with_something_completed_turn2'] = self.turned_top_set_with_something_completed_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_set_with_something_completed_turn2'] = self.turned_some_set_with_something_completed_turn2
        hand_ratings_turn2_draw['weaker_draw']['turned_some_straight_and_flush_draw_turn2'] = self.turned_some_straight_and_flush_draw_turn2

        # ABSOLUTE NUTS
        # flop1
        hand_ratings_turn1_made['absolute_nuts']['turned_quads_turn1'] = self.turned_quads_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_overhouse_turn1'] = self.turned_overhouse_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_nut_flush_turn1'] = self.turned_nut_flush_turn1
        hand_ratings_turn1_made['absolute_nuts']['turned_straight_flush_on_turn1'] = self.turned_straight_flush_on_turn1
        # flop2
        hand_ratings_turn2_made['absolute_nuts']['turned_quads_turn2'] = self.turned_quads_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_overhouse_turn2'] = self.turned_overhouse_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_nut_flush_turn2'] = self.turned_nut_flush_turn2
        hand_ratings_turn2_made['absolute_nuts']['turned_straight_flush_on_turn2'] = self.turned_straight_flush_on_turn2

        # SHARED NUTS
        # flop1
        hand_ratings_turn1_made['shared_nuts']['turned_nut_straight_turn1'] = self.turned_nut_straight_turn1
        # flop2
        hand_ratings_turn2_made['shared_nuts']['turned_nut_straight_turn2'] = self.turned_nut_straight_turn2

        # STRONG BACKUP HAND
        # flop1
        hand_ratings_turn1_made['strong_backup_hand']['turned_some_set_nothing_completed_turn1'] = self.turned_some_set_nothing_completed_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_top_two_pair_turn1'] = self.turned_top_two_pair_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_flush_draw_turn1'] = self.turned_two_pair_with_top_pair_and_flush_draw_turn1
        hand_ratings_turn1_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_straight_draw_turn1'] = self.turned_two_pair_with_top_pair_and_straight_draw_turn1
        # flop2
        hand_ratings_turn2_made['strong_backup_hand']['turned_some_set_nothing_completed_turn2'] = self.turned_some_set_nothing_completed_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_top_two_pair_turn2'] = self.turned_top_two_pair_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_flush_draw_turn2'] = self.turned_two_pair_with_top_pair_and_flush_draw_turn2
        hand_ratings_turn2_made['strong_backup_hand']['turned_two_pair_with_top_pair_and_straight_draw_turn2'] = self.turned_two_pair_with_top_pair_and_straight_draw_turn2
        # MADE HAND POTENTIALLY DOMINATE
        # flop1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_nut_house_with_overhouse_avail_turn1'] = self.turned_nut_house_with_overhouse_avail_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_underhouse_turn1'] = self.turned_underhouse_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_second_nut_house_turn1'] = self.turned_second_nut_house_turn1
        hand_ratings_turn1_made['made_hand_but_pot_dominated']['turned_weak_house_turn1'] = self.turned_weak_house_turn1
        # flop2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_nut_house_with_overhouse_avail_turn2'] = self.turned_nut_house_with_overhouse_avail_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_underhouse_turn2'] = self.turned_underhouse_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_second_nut_house_turn2'] = self.turned_second_nut_house_turn2
        hand_ratings_turn2_made['made_hand_but_pot_dominated']['turned_weak_house_turn2'] = self.turned_weak_house_turn2

        did_I_hit_anything_on_turn = False
        # print and log what I hit on flop
        for made_hands in hand_ratings_turn1_made:
            for hand in hand_ratings_turn1_made[made_hands]:
                if hand_ratings_turn1_made[made_hands][hand]:
                    print(f'I hit the following on the TURN: {hand}')
                    logger.info(f' I hit the following on the TURN: {hand}')
                    did_I_hit_anything_on_turn = True

        for made_hands in hand_ratings_turn1_draw:
            for hand in hand_ratings_turn1_draw[made_hands]:
                if hand_ratings_turn1_draw[made_hands][hand]:
                    print(f'I hit the following on the TURN: {hand}')
                    logger.info(f'I hit the following on the TURN: {hand}')
                    did_I_hit_anything_on_turn = True
        # add if I hit nothing then print log I hit nothing on the flop
        if not did_I_hit_anything_on_turn:
            print('I did not hit anything on TURN')
            logger.info('I did not hit anything on TURN')

        # summary of what I hit on turn
        hand_ratings_turn1_summary = dict()
        hand_ratings_turn2_summary = dict()

        # for the 'any()' below see the comments of this function
        hand_ratings_turn1_summary['absolute_nuts'] = True if any([card for card in hand_ratings_turn1_made['absolute_nuts'].values()]) else False
        hand_ratings_turn1_summary['shared_nuts'] = True if any([card for card in hand_ratings_turn1_made['shared_nuts'].values()]) else False
        hand_ratings_turn1_summary['strong_backup_hand'] = True if any([card for card in hand_ratings_turn1_made['strong_backup_hand'].values()]) else False
        hand_ratings_turn1_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_turn1_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_turn1_summary['stronger_draw'] = True if any([card for card in hand_ratings_turn1_draw['stronger_draw'].values()]) else False
        hand_ratings_turn1_summary['weaker_draw'] = True if any([card for card in hand_ratings_turn1_draw['weaker_draw'].values()]) else False

        hand_ratings_turn2_summary['absolute_nuts'] = True if any([card for card in hand_ratings_turn2_made['absolute_nuts'].values()]) else False
        hand_ratings_turn2_summary['shared_nuts'] = True if any([card for card in hand_ratings_turn2_made['shared_nuts'].values()]) else False
        hand_ratings_turn2_summary['strong_backup_hand'] = True if any([card for card in hand_ratings_turn2_made['strong_backup_hand'].values()]) else False
        hand_ratings_turn2_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_turn2_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_turn2_summary['stronger_draw'] = True if any([card for card in hand_ratings_turn2_draw['stronger_draw'].values()]) else False
        hand_ratings_turn2_summary['weaker_draw'] = True if any([card for card in hand_ratings_turn2_draw['weaker_draw'].values()]) else False

        print(f'hand_ratings_turn1_summary looks like: {hand_ratings_turn1_summary}')
        logger.info(f'hand_ratings_turn1_summary looks like: {hand_ratings_turn1_summary}')
        print(f'hand_ratings_turn2_summary looks like: {hand_ratings_turn2_summary}')
        logger.info(f'hand_ratings_turn2_summary looks like: {hand_ratings_turn2_summary}')

        return (hand_ratings_turn1_made, hand_ratings_turn2_made, hand_ratings_turn1_draw,
                hand_ratings_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary)

    def did_board_pair_on_turn(self):
        is_turn1_paired, is_turn2_paired = False, False
        is_turn1_top_card_paired, is_turn2_top_card_paired = False, False
        highest_num_on_turn1 = self.turn1_nums[0]
        highest_num_on_turn2 = self.turn2_nums[0]

        if len(set(self.turn1_nums)) < 4:
            is_turn1_paired = True
        if is_turn1_paired:
            if self.turn1_nums.count(highest_num_on_turn1) >= 2:
                is_turn1_top_card_paired = True
        if len(set(self.turn2_nums)) < 4:
            is_turn2_paired = True
        if is_turn2_paired:
            if self.turn2_nums.count(highest_num_on_turn2) >= 2:
                is_turn2_top_card_paired = True
        return is_turn1_paired, is_turn1_top_card_paired, is_turn2_paired, is_turn2_top_card_paired

    def two_card_straight_flush_combis_on_turn_generator(self):
        """
        Returns all two card combis that make a straight flush on turn.
        Two big things to consider:
        1)
        Exactly the same as on the flop, but one tiny consideration is to look
        at the 4th card on the turn and see if it coincides with any of the straight flush cards.
        e.g. if looking at first three turn cards, and straight flush combi is [[8, 'S'], [7, 'S']],
             but [7, 'S'] is the turn card, then need to do [[8, 'S'], [6, 'S']].
        The fact that everythign is sorted should help big time; lets us consider first 3 cards then second 3 cards.

        2)
        One thing I didn't consider with comparing first to third and second to fourth is that other combis can exist,
        especially if the board is paired.
        Better approach is to gather all the nums with the same suit (this guarantees no pairs),
        then check those 3 cards at a time.

        Start with a count of suits, if any suit count >= 3, then look at its nums.
        n.b. THERE CAN ONLY BE ONE OF SUCH SUIT! - IF THERE IS ONE.
        """
        turn1_suit = [card[1] for card in self.turn1]
        turn2_suit = [card[1] for card in self.turn2]
        suit_counter_turn1 = Counter(turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(turn2_suit)
        flush_suit_turn1 = None
        flush_suit_turn2 = None

        for suit in suit_counter_turn1:
            if suit_counter_turn1[suit] >= 3:
                flush_suit_turn1 = suit
        for suit in suit_counter_turn2:
            if suit_counter_turn2[suit] >= 3:
                flush_suit_turn2 = suit

        two_card_straight_flush_combis_on_turn = []
        # turn1_nums will be of length 0, 3 or 4
        turn1_nums = [card[0] for card in self.turn1 if card[1] == flush_suit_turn1]
        turn2_nums = [card[0] for card in self.turn2 if card[1] == flush_suit_turn2]

        if self.did_flush_completed_on_turn1:
            if turn1_nums:
                for i in range(2):  # consider first to third cards on turn then second to fourth card
                    # No need to consider paired cards, because turn1_nums and turn2_nums consist of card of the same suit only
                    if i == 0:
                        highest_turn_num = turn1_nums[0]
                        lowest_turn_num = turn1_nums[2]
                    elif i == 1 and len(turn1_nums) == 4:
                        highest_turn_num = turn1_nums[1]
                        lowest_turn_num = turn1_nums[3]
                    else:
                        break

                    # Check for straight flush combis
                    if highest_turn_num - lowest_turn_num > 4:
                        # no straight flush, cards are too far apart
                        pass
                    else:
                        # one gapper 9 7 6
                        if highest_turn_num - lowest_turn_num == 3:
                            gap_card = None
                            for gap in range(lowest_turn_num, highest_turn_num + 1):
                                if gap not in turn1_nums:
                                    gap_card = gap
                                    break
                            # 10, 8
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num + 1, flush_suit_turn1], [gap_card, flush_suit_turn1]])
                            # 8 5
                            two_card_straight_flush_combis_on_turn.append([[gap_card, flush_suit_turn1], [lowest_turn_num - 1, flush_suit_turn1]])

                        # two gapper 9 6 5
                        if highest_turn_num - lowest_turn_num == 4:
                            two_straight_num_card = []  # 7 8
                            for gap in range(lowest_turn_num, highest_turn_num):
                                if gap not in turn1_nums:
                                    two_straight_num_card.append(gap)
                            two_straight_num_card = two_straight_num_card
                            two_card_straight_flush_combis_on_turn.append([[two_straight_num_card[1], flush_suit_turn1], [two_straight_num_card[0], flush_suit_turn1]])

                        # no gapper 9 8 7
                        if highest_turn_num - lowest_turn_num == 2:
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num+2, flush_suit_turn1], [highest_turn_num+1, flush_suit_turn1]])
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num+1, flush_suit_turn1], [lowest_turn_num-1, flush_suit_turn1]])
                            two_card_straight_flush_combis_on_turn.append([[lowest_turn_num-1, flush_suit_turn1], [lowest_turn_num-2, flush_suit_turn1]])

        if self.did_flush_completed_on_turn2:
            if turn2_nums:
                for i in range(2):  # consider first to third cards on turn then second to fourth card
                    if i == 0:
                        highest_turn_num = turn2_nums[0]
                        lowest_turn_num = turn2_nums[2]
                    elif i == 1 and len(turn2_nums) == 4:
                        highest_turn_num = turn2_nums[1]
                        lowest_turn_num = turn2_nums[3]
                    else:
                        break

                    # Check for straight flush combis
                    if highest_turn_num - lowest_turn_num > 4:
                        # no straight flush, cards are too far apart
                        pass
                    else:
                        # one gapper 9 7 6
                        if highest_turn_num - lowest_turn_num == 3:
                            gap_card = None
                            for gap in range(lowest_turn_num, highest_turn_num + 1):
                                if gap not in turn1_nums:
                                    gap_card = gap
                                    break
                            # 10, 8
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num + 1, flush_suit_turn2], [gap_card, flush_suit_turn2]])
                            # 8 5
                            two_card_straight_flush_combis_on_turn.append([[gap_card, flush_suit_turn2], [lowest_turn_num - 1, flush_suit_turn2]])

                        # two gapper 9 6 5
                        if highest_turn_num - lowest_turn_num == 4:
                            two_straight_num_card = []  # 7 8
                            for gap in range(lowest_turn_num, highest_turn_num):
                                if gap not in turn1_nums:
                                    two_straight_num_card.append(gap)
                            two_straight_num_card = two_straight_num_card
                            two_card_straight_flush_combis_on_turn.append([[two_straight_num_card[1], flush_suit_turn2], [two_straight_num_card[0], flush_suit_turn2]])

                        # no gapper 9 8 7
                        if highest_turn_num - lowest_turn_num == 2:
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num+2, flush_suit_turn2], [highest_turn_num+1, flush_suit_turn2]])
                            two_card_straight_flush_combis_on_turn.append([[highest_turn_num+1, flush_suit_turn2], [lowest_turn_num-1, flush_suit_turn2]])
                            two_card_straight_flush_combis_on_turn.append([[lowest_turn_num-1, flush_suit_turn2], [lowest_turn_num-2, flush_suit_turn2]])

        return two_card_straight_flush_combis_on_turn

    def two_card_straight_draw_combis_on_turn(self):
        """Way to do it is iterate through each nums on turn.
           And compare it its right nums;
           1) if gap is 0 (difference of 1 between nums):
                - check card to its left, and two to its left,
                    if it is not a flop card, then add that to the two card combi.
                - check one to its left, and one to the right of the right card we are comparing to, and add same as above.
                - check one right to right card and two right to right card, and add same as above.
              if gap is 1:
                - check left to current card and right card to current card being iterated over; if not flop cards, add to combi
                - check right card to current card, and right card to right card; if not flop cards, add to combi
              if gap is 2:
                - if left card to left card and right card to right card is not in flop, then add the two gapper to the combi,

            N.B. Just thinking ahead, there are times where my straight plays even if board is paied, so I'm wondering
            if I should nullify if board is paired. I think so. Let's play tight.`

        (R)!!! A note as reminder and TO DO.
        In this function, simply collect all 2 card combis that make the straight draw.
        DO NOT NULLIFY here. NULLIFY in functions where I say I have flopped striaght completed for example.

        TO DO: Where I have used this function or two_card_straight_combi's as a point to nullify.
        Change that, I know I have used it in some places.
           """
        two_card_turn1_straight_draw_combis = []
        two_card_turn2_straight_draw_combis = []
        for pos,num in enumerate(self.turn1_nums):
            if pos <= 2:  # second last card is in position 2
                if num - self.turn1_nums[pos+1] == 1:  # 10 9
                    if num + 2 not in self.turn1_nums and num + 1 not in self.turn1_nums:  # 12 11
                        two_card_turn1_straight_draw_combis.append([num + 2, num + 1])
                    if num + 1 not in self.turn1_nums and self.turn1_nums[pos+1] - 1 not in self.turn1_nums:  # 11 8
                        two_card_turn1_straight_draw_combis.append([num + 1, self.turn1_nums[pos+1] - 1])
                    if self.turn1_nums[ pos + 1] - 1 not in self.turn1_nums and self.turn1_nums[ pos + 1] - 2 not in self.turn1_nums:  # 8 7
                        two_card_turn1_straight_draw_combis.append([self.turn1_nums[ pos + 1] - 1, self.turn1_nums[ pos + 1] - 2])
                elif num - self.turn1_nums[pos+1] == 2:  # 10 8
                    if num + 1 not in self.turn1_nums and num - 1 not in self.turn1_nums:  # 11 9
                        two_card_turn1_straight_draw_combis.append([num + 1, num - 1])
                    if num - 1 not in self.turn1_nums and self.turn1_nums[pos+1] - 1 not in self.turn1_nums:  # 9 8
                        two_card_turn1_straight_draw_combis.append([num - 1, self.turn1_nums[pos+1] - 1])
                elif num - self.turn1_nums[pos + 1] == 2:  # 10 7
                    if num - 1 not in self.turn1_nums and num - 2 not in self.turn1_nums:  # 9 8
                        two_card_turn1_straight_draw_combis.append([num - 1, num - 2])

        for pos,num in enumerate(self.turn2_nums):
            if pos <= 2:  # second last card is in position 2
                if num - self.turn2_nums[pos+1] == 1:  # 10 9
                    if num + 2 not in self.turn2_nums and num + 1 not in self.turn2_nums:  # 12 11
                        two_card_turn2_straight_draw_combis.append([num + 2, num + 1])
                    if num + 1 not in self.turn2_nums and self.turn2_nums[pos+1] - 1 not in self.turn2_nums:  # 11 8
                        two_card_turn2_straight_draw_combis.append([num + 1, self.turn2_nums[pos+1] - 1])
                    if self.turn2_nums[ pos + 1] - 1 not in self.turn2_nums and self.turn2_nums[ pos + 1] - 2 not in self.turn2_nums:  # 8 7
                        two_card_turn2_straight_draw_combis.append([self.turn2_nums[ pos + 1] - 1, self.turn2_nums[ pos + 1] - 2])
                elif num - self.turn2_nums[pos+1] == 2:  # 10 8
                    if num + 1 not in self.turn2_nums and num - 1 not in self.turn2_nums:  # 11 9
                        two_card_turn2_straight_draw_combis.append([num + 1, num - 1])
                    if num - 1 not in self.turn2_nums and self.turn2_nums[pos+1] - 1 not in self.turn2_nums:  # 9 8
                        two_card_turn2_straight_draw_combis.append([num - 1, self.turn2_nums[pos+1] - 1])
                elif num - self.turn2_nums[pos + 1] == 2:  # 10 7
                    if num - 1 not in self.turn2_nums and num - 2 not in self.turn2_nums:  # 9 8
                        two_card_turn2_straight_draw_combis.append([num - 1, num - 2])

        # Remove any combis where num is > 14 or < 1
        valid_nums_range = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        final_two_card_turn1_straight_draw_combis = []
        final_two_card_turn2_straight_draw_combis = []
        for combi in two_card_turn1_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_turn1_straight_draw_combis.append(combi)
        for combi in two_card_turn2_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_turn2_straight_draw_combis.append(combi)
        return final_two_card_turn1_straight_draw_combis, final_two_card_turn2_straight_draw_combis

    def turned_straight_draw_turn(self):
        turned_nut_straight_draw_turn1 = False
        turned_nut_straight_draw_turn2 = False
        turned_any_straight_draw_turn1 = False
        turned_any_straight_draw_turn2 = False
        if self.two_card_straight_draw_combis_on_turn1:  # need to check as I am referencing [0] in line below this
            turned_nut_straight_draw_turn1 = True if all(num in self.num_list for num in self.two_card_straight_draw_combis_on_turn1[0]) else False
        if self.two_card_straight_draw_combis_on_turn2:
            turned_nut_straight_draw_turn2 = True if all(num in self.num_list for num in self.two_card_straight_draw_combis_on_turn2[0]) else False
        if self.two_card_straight_draw_combis_on_turn1:
            for combi in self.two_card_straight_draw_combis_on_turn1:
                if all(num in self.num_list for num in combi):
                    turned_any_straight_draw_turn1 = True
                    break
        if self.two_card_straight_draw_combis_on_turn2:
            for combi in self.two_card_straight_draw_combis_on_turn2:
                if all(num in self.num_list for num in combi):
                    turned_any_straight_draw_turn2 = True
                    break

        # Nullify if I have the nut straight
        if self.turned_nut_straight_turn1:
            turned_nut_straight_draw_turn1 = False
            turned_any_straight_draw_turn1 = False
        if self.turned_nut_straight_turn2:
            turned_nut_straight_draw_turn2 = False
            turned_any_straight_draw_turn2 = False

        return turned_nut_straight_draw_turn1, turned_nut_straight_draw_turn2,turned_any_straight_draw_turn1, turned_any_straight_draw_turn2

    def flush_completed_on_turn(self):
        """
        This function will return:
        1) if there is a flush completed on turn
        2) nut flush nums
        3) nut flush suit
        4) second nut flush nums
        5) second nut flush suit

        Previously I did not consider before what happens if the nut flush nums is on the other board,
        I am considering it now in the logic below.
        """
        turn1_suit = [card[1] for card in self.turn1]
        turn2_suit = [card[1] for card in self.turn2]

        suit_counter_turn1 = Counter(turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})

        is_flush_completed_turn1 = True if any(suit_counter_turn1[count] >= 3 for count in suit_counter_turn1) else False
        is_flush_completed_turn2 = True if any(suit_counter_turn2[count] >= 3 for count in suit_counter_turn2) else False
        nut_flush_nums_turn1 = None
        nut_flush_nums_turn2 = None
        nut_flush_suit_turn1 = None
        nut_flush_suit_turn2 = None
        second_nut_flush_nums_turn1 = None
        second_nut_flush_nums_turn2 = None

        if is_flush_completed_turn1:
            for suit in suit_counter_turn1:
                if suit_counter_turn1[suit] >= 3:
                    nut_flush_suit_turn1 = suit
            # Look for the nut flush nums - check on other board, as it could be there
            potential_nut_flush_nums_turn1 = 14
            for _ in range(14):
                if [potential_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn1 and \
                   [potential_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn2:
                    nut_flush_nums_turn1 = potential_nut_flush_nums_turn1
                    break
                else:
                    potential_nut_flush_nums_turn1 -= 1
            # look for second nut flush nums
            if potential_nut_flush_nums_turn1:
                potential_second_nut_flush_nums_turn1 = potential_nut_flush_nums_turn1 - 1
                for _ in range(14):
                    if [potential_second_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn1 and \
                       [potential_second_nut_flush_nums_turn1, nut_flush_suit_turn1] not in self.turn2:
                        second_nut_flush_nums_turn1 = potential_second_nut_flush_nums_turn1
                        break
                    else:
                        potential_second_nut_flush_nums_turn1 -= 1

        if is_flush_completed_turn2:
            for suit in suit_counter_turn2:
                if suit_counter_turn2[suit] >= 3:
                    nut_flush_suit_turn2 = suit
            # Look for the nut flush nums - check on other board, as it could be there
            potential_nut_flush_nums_turn2 = 14
            for _ in range(14):
                if [potential_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn1 and \
                   [potential_nut_flush_nums_turn2, nut_flush_suit_turn2] not in self.turn2:
                    nut_flush_nums_turn2 = potential_nut_flush_nums_turn2
                    break
                else:
                    potential_nut_flush_nums_turn2 -= 1
            # look for second nut flush nums
            if potential_nut_flush_nums_turn2:
                potential_second_nut_flush_nums_turn2 = potential_nut_flush_nums_turn2 - 1
                for _ in range(14):
                    if [potential_second_nut_flush_nums_turn2, nut_flush_suit_turn1] not in self.turn1 and \
                       [potential_second_nut_flush_nums_turn2, nut_flush_suit_turn1] not in self.turn2:
                        second_nut_flush_nums_turn2 = potential_second_nut_flush_nums_turn2
                        break
                    else:
                        potential_second_nut_flush_nums_turn2 -= 1

        # Nullify if board is paired
        if self.did_board_pair_on_turn1:
            is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1, second_nut_flush_nums_turn1 = False, None, None, None
        if self.did_board_pair_on_turn2:
            is_flush_completed_turn2, nut_flush_nums_turn2, nut_flush_suit_turn2, second_nut_flush_nums_turn2 = False, None, None, None

        return is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1, is_flush_completed_turn2, \
               nut_flush_nums_turn2, nut_flush_suit_turn2, second_nut_flush_nums_turn1, second_nut_flush_nums_turn2

    @staticmethod
    def any_straight_completed_on_turn(turn):
        """
        This function will return:
        1) If there is a made straight on the turn
        2) A list of two card combis that complete the straight

        Check if there's a straight by look at 3 cards at a time, and since it is sorted we need to check 2 lots of 3,
        as there are only 4 cards.
        There is a made straight only if the gap between the 3 cards is no more than 4.
        e.g. 10, 7, 6 or 10, 8, 6 or 10 9 8

        self.turn1 looks like [[13, 'S'], [10, 'C'], [9, 'S'], [8, 'C']]
        """
        two_card_completing_straights = []
        turn_numbers = [card[0] for card in turn]
        num1_r = turn_numbers[0]
        num2_r = turn_numbers[1]
        num3_r = turn_numbers[2]
        num4_r = turn_numbers[3]
        num5_r = None
        # adjustment to consider Ace as 1 as well
        if num1_r == 14:
            num5_r = 1
            turn_numbers += [1]
        num1, num2, num3 = num1_r, num2_r, num3_r
        for i in range(3):
            if i == 1:
                # checking if there is straight btw second, third and fourth card
                num1, num2, num3 = num2_r, num3_r, num4_r
            if i == 2 and num5_r:
                num1, num2, num3 = num3_r, num4_r, num5_r
            if (num1 - num2) + (num2 - num3) <= 4:
                # edge case - if 14 is ever part of straight, only one straight combi possible
                if num1 == 14:
                    two_card_completing_straights += [[num for num in reversed(range(10, 15)) if num not in turn_numbers]]
                # 10 7 6 or 10 9 6
                elif (num1 - num2) == 3 or (num2 - num3) == 3:
                    two_card_completing_straights += [[num for num in range(num3, num1+1) if num not in turn_numbers]]
                # 10 8 6
                elif (num1 - num2) == 2 and (num2 - num3) == 2:
                    two_card_completing_straights += [[num1-1, num2-1]]
                # 10 9 7
                elif (num1 - num2) == 1 and (num2 - num3) == 2:
                    two_card_completing_straights += [[num1+1, num2-1], [num2-1, num3-1]]
                # 10 8 7
                elif (num1 - num2) == 2 and (num2 - num3) == 1:
                    two_card_completing_straights += [[num1+1, num1-1], [num1-1, num3-1]]
                # 10 9 8
                elif (num1 - num2) == 1 and (num2 - num3) == 1:
                    # edge case if highest card is 14 or 13
                    if num1 == 14:
                        two_card_completing_straights += [[num3-1, num3-2]]
                    elif num1 == 13:
                        two_card_completing_straights += [[num1+1, num3-1], [num3-1, num3-2]]
                    else:
                        two_card_completing_straights += [[num1+2, num1+1], [num1+1, num3-1], [num3-1, num3-2]]

        if two_card_completing_straights:
            # Next few lines removes duplicates
            two_card_completing_straights.sort(reverse=True)
            two_card_completing_straights = list(two_card_completing_straights for two_card_completing_straights, _ in itertools.groupby(two_card_completing_straights))
            for pos, two_card in enumerate(two_card_completing_straights):
                two_card_completing_straights[pos] = sorted(two_card, reverse=True)
            return True, two_card_completing_straights
        return False, two_card_completing_straights

    def two_cards_completing_AKQJ10_straight_turn(self):
        """Returns all two card combinations that make the nut straight AKQJ10.
        Note initially you would think there is just one combination,
        but one big edge case is if we have AKQ10 for example, or any four of the five
        cards on the turn, then a lot of combinations make the nut straight."""
        two_cards_completing_AKQJ10_straight_turn1 = []
        two_cards_completing_AKQJ10_straight_turn2 = []
        turn1_nums_set = set([card[0] for card in self.turn1])
        turn2_nums_set = set([card[0] for card in self.turn2])
        turn1_nums_in_AKQJ10 = set()
        turn2_nums_in_AKQJ10 = set()
        AKQJ10_numbers = {14, 13, 12, 11, 10}
        count_of_num_in_AKQJ10_turn1 = 0
        count_of_num_in_AKQJ10_turn2 = 0

        for num in turn1_nums_set:
            if num in AKQJ10_numbers:
                count_of_num_in_AKQJ10_turn1 += 1
                turn1_nums_in_AKQJ10.add(num)
        for num in turn2_nums_set:
            if num in AKQJ10_numbers:
                count_of_num_in_AKQJ10_turn2 += 1
                turn2_nums_in_AKQJ10.add(num)

        if count_of_num_in_AKQJ10_turn1 == 3:
            two_cards_completing_AKQJ10_straight_turn1.append(list(AKQJ10_numbers - turn1_nums_in_AKQJ10))
        if count_of_num_in_AKQJ10_turn2 == 3:
            two_cards_completing_AKQJ10_straight_turn2.append(list(AKQJ10_numbers - turn1_nums_in_AKQJ10))
        if count_of_num_in_AKQJ10_turn1 == 4:
            the_one_AKQJ10_num_not_in_turn1 = AKQJ10_numbers - turn1_nums_in_AKQJ10
            the_one_AKQJ10_num_not_in_turn1 = the_one_AKQJ10_num_not_in_turn1.pop()  # popping the one item in the set out
            for num in AKQJ10_numbers:
                if num != the_one_AKQJ10_num_not_in_turn1:
                    two_cards_completing_AKQJ10_straight_turn1.append([num,the_one_AKQJ10_num_not_in_turn1])
        if count_of_num_in_AKQJ10_turn2 == 4:
            the_one_AKQJ10_num_not_in_turn2 = AKQJ10_numbers - turn2_nums_in_AKQJ10
            the_one_AKQJ10_num_not_in_turn2 = the_one_AKQJ10_num_not_in_turn2.pop()  # popping the one item in the set out
            for num in AKQJ10_numbers:
                if num != the_one_AKQJ10_num_not_in_turn2:
                    two_cards_completing_AKQJ10_straight_turn2.append([num,the_one_AKQJ10_num_not_in_turn2])

        # Make it so that the nums inside each combi goes from highest to lowest, this is used in some places
        for enum,combi in enumerate(two_cards_completing_AKQJ10_straight_turn1):
            two_cards_completing_AKQJ10_straight_turn1[enum] = sorted(combi, reverse=True)
        for enum,combi in enumerate(two_cards_completing_AKQJ10_straight_turn2):
            two_cards_completing_AKQJ10_straight_turn2[enum] = sorted(combi, reverse=True)
        # Then sort by combi from highest to lowest
        two_cards_completing_AKQJ10_straight_turn1 = sorted(two_cards_completing_AKQJ10_straight_turn1, reverse=True)
        two_cards_completing_AKQJ10_straight_turn2 = sorted(two_cards_completing_AKQJ10_straight_turn2, reverse=True)

        # Nullifying
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            two_cards_completing_AKQJ10_straight_turn1 = []
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            two_cards_completing_AKQJ10_straight_turn2 = []

        return two_cards_completing_AKQJ10_straight_turn1, two_cards_completing_AKQJ10_straight_turn2

    def any_flush_draw_on_turn(self):
        """
        This function will return two things;:
        1) If there is a flush draw available on the turn
        2) [The nut flush draw num, The nut flush draw suit]
        N.B. 2) is a list of nut flush num,suit ; because there could be up to two flush draws on the turn!
        i.e. it is a list holding lists of 2 items.

        I did not consider if the nut flush nums is on the other board before, but now it is in the logic below.
        """
        turn1_suit = [card[1] for card in self.turn1]
        turn2_suit = [card[1] for card in self.turn2]

        suit_counter_turn1 = Counter(turn1_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})
        suit_counter_turn2 = Counter(turn2_suit)  # Counter({'C': 2, 'S': 1, 'H': 1})

        is_any_flush_draw_on_turn1 = True if any(suit_counter_turn1[count] == 2 for count in suit_counter_turn1) else False
        is_any_flush_draw_on_turn2 = True if any(suit_counter_turn2[count] == 2 for count in suit_counter_turn2) else False

        list_of_nut_flush_draw_num_suit_on_turn1 = []
        list_of_nut_flush_draw_num_suit_on_turn2 = []

        # Collect all the flush draw suits (can be at most 2)
        list_of_flush_draw_suit_turn1 = []  # can be at most two items in this list
        for suit in suit_counter_turn1:
            if suit_counter_turn1.get(suit) == 2:  # needs to have a count of 2 of a cetain suit to be a flush draw
                list_of_flush_draw_suit_turn1.append(suit)
        if list_of_flush_draw_suit_turn1:
            for suit in list_of_flush_draw_suit_turn1:
                nut_flush_suit_turn1 = suit
                # look for nut flush nums
                potential_nut_flush_nums = 14
                for _ in range(14):
                    # looking for the nut flush nums
                    if [potential_nut_flush_nums, nut_flush_suit_turn1] not in self.turn1 and \
                       [potential_nut_flush_nums, nut_flush_suit_turn1] not in self.turn2:
                        list_of_nut_flush_draw_num_suit_on_turn1.append([potential_nut_flush_nums, nut_flush_suit_turn1])
                        break
                    else:
                        potential_nut_flush_nums -= 1

        list_of_flush_draw_suit_turn2 = []  # can be at most two items in this list
        for suit in suit_counter_turn2:
            if suit_counter_turn2.get(suit) == 2:
                list_of_flush_draw_suit_turn2.append(suit)
        if list_of_flush_draw_suit_turn2:
            for suit in list_of_flush_draw_suit_turn2:
                nut_flush_suit_turn2 = suit
                # look for nut flush nums
                potential_nut_flush_nums = 14
                for _ in range(14):
                    if [potential_nut_flush_nums, nut_flush_suit_turn2] not in self.turn1 and \
                       [potential_nut_flush_nums, nut_flush_suit_turn2] not in self.turn2:
                        list_of_nut_flush_draw_num_suit_on_turn2.append([potential_nut_flush_nums, nut_flush_suit_turn2])
                        break
                    else:
                        potential_nut_flush_nums -= 1

        # Nullify if board paired
        if self.board_pair_top_card_turn1:
            is_any_flush_draw_on_turn1 = False
            list_of_nut_flush_draw_num_suit_on_turn1 = []
        if self.board_pair_top_card_turn2:
            is_any_flush_draw_on_turn2 = False
            list_of_nut_flush_draw_num_suit_on_turn2 = []

        return (is_any_flush_draw_on_turn1, list_of_nut_flush_draw_num_suit_on_turn1,
                is_any_flush_draw_on_turn2, list_of_nut_flush_draw_num_suit_on_turn2)

    def is_any_set_my_hand_turn(self):
        is_top_set_in_my_hand_turn1 = False
        is_top_set_in_my_hand_turn2 = False
        is_any_set_in_my_hand_turn1 = False
        is_any_set_in_my_hand_turn2 = False
        turn1_num = [card[0] for card in self.turn1]
        turn2_num = [card[0] for card in self.turn2]

        if self.num_list.count(turn1_num[0]) >= 2:
            is_top_set_in_my_hand_turn1 = True
        if any(self.num_list.count(num) >= 2 for num in turn1_num):
            is_any_set_in_my_hand_turn1 = True

        if self.num_list.count(turn2_num[0]) >= 2:
            is_top_set_in_my_hand_turn2 = True
        if any(self.num_list.count(num) >= 2 for num in turn2_num):
            is_any_set_in_my_hand_turn2 = True

        return is_top_set_in_my_hand_turn1, is_top_set_in_my_hand_turn2, is_any_set_in_my_hand_turn1, is_any_set_in_my_hand_turn2

    def any_wrap_draw_on_turn(self, turn):
        """
        This function returns
        1) if there is a wrap draw possible on the turn
        2) A lit of all 3 card wrap combinations

        I thought about writing a function for straight draw, but not worth it - not enough equity to play it;
        even if you have a pure wrap draw on turn, you are only 25% at best to hit it on the river.

        Also, haven't considered lower wrap with ace! E.g. if 14 13 5 2 ; I consider 4,3,1 to be a wrap, but I need
        to map 1 to ACE! - something to do in future.

        Also, note that I think in some cases we go over 14, and some go under 1.
        Initially I thought this is okay, but IT IS NOT!!!
        Because in other functions I reference three_card_wrap_combis_on_turn[0] to be the nut wrap for example.
        So remove any that are not real, i.e. that go above 15.
        """
        turn_nums = [card[0] for card in turn]
        three_card_wrap_combis_on_turn = []

        # 12 8 3 2  - three gapper wrap between first two cards, second and third card, and third and fourth card
        if turn_nums[0] - turn_nums[1] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[0]-3])
        if turn_nums[1] - turn_nums[2] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[1]-3])
        if turn_nums[2] - turn_nums[3] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[2]-2, turn_nums[2]-3])

        # 10 7 5 2 - two gapper first two cards; the third card must be 5 or lower or a made straight is on board - 2 gapper wrap
        if turn_nums[0] - turn_nums[1] == 3 and turn_nums[1] - turn_nums[2] > 1:
            if not turn_nums[0] == 14:
                three_card_wrap_combis_on_turn.append([turn_nums[0]+1, turn_nums[0]-1, turn_nums[0]-2])
                three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[1]-1])
            else:
                # edge case, if first card on flop is 14, we can't wrap higher than it
                three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[2]-1])
        # 13 8 5 2 - two gapper second and third card; first card must be larger than 9 and fourth card mus be smaller tha 4, otherwise made straight is on board
        if turn_nums[1] - turn_nums[2] == 3 and turn_nums[0] - turn_nums[1] > 1 and turn_nums[2] - turn_nums[3] > 1:
            # no edge case possible, turn_nums[0] cannot be 14 or 13 and for the above condition to be met
            three_card_wrap_combis_on_turn.append([turn_nums[1]+1, turn_nums[1]-1, turn_nums[1]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[2]-1])
        # 14 13 7 4 - two gapper third and fourth card;
        if turn_nums[2] - turn_nums[3] == 3 and turn_nums[1] - turn_nums[2] > 1:
            three_card_wrap_combis_on_turn.append([turn_nums[2]+1, turn_nums[2]-1, turn_nums[2]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[2]-2, turn_nums[3]-1])

        # 10 8 3 2 - one gapper first two cards;
        if turn_nums[0] - turn_nums[1] == 2:
            if turn_nums[1] - turn_nums[2] >= 3:  # make sure enough gap so no made straight possible
                three_card_wrap_combis_on_turn.append([turn_nums[0]+2, turn_nums[0]+1, turn_nums[0]-1])  # 12, 11, 9
                three_card_wrap_combis_on_turn.append([turn_nums[0]+1, turn_nums[0]-1, turn_nums[1]-1])  # 11, 9, 7
                three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[1]-1, turn_nums[1]-2])  # 9, 7, 6
        # 14 9 7 2  - one gapper second and third card
        if turn_nums[1] - turn_nums[2] == 2:
            if turn_nums[0] - turn_nums[1] >= 3 and turn_nums[2] - turn_nums[3] >= 3:
                three_card_wrap_combis_on_turn.append([turn_nums[1]+2, turn_nums[1]+1, turn_nums[1]-1])  # 11, 10, 8
                three_card_wrap_combis_on_turn.append([turn_nums[1]+1, turn_nums[1]-1, turn_nums[2]-1])  # 10, 8, 8
                three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[2]-1, turn_nums[2]-2])  # 8, 6, 5
        # 14 9 4 2  - one gapper third and fourth card
        if turn_nums[2] - turn_nums[3] == 2:
            if turn_nums[1] - turn_nums[2] >= 3:
                three_card_wrap_combis_on_turn.append([turn_nums[2]+2, turn_nums[2]+1, turn_nums[2]-1])  # 11, 10, 8
                three_card_wrap_combis_on_turn.append([turn_nums[2]+1, turn_nums[2]-1, turn_nums[3]-1])  # 10, 8, 8
                three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[3]-1, turn_nums[3]-2])  # 8, 6, 5

        # no gapper btw first two cards: 14 13 4 2, second and third card: 14 9 8 2, or third and fourth card: 14 9 3 2
        if turn_nums[0] - turn_nums[1] == 1 and turn_nums[1] - turn_nums[2] > 3:
            # difference between second and third card must be more than 3, or a made straight is on board
            if turn_nums[0] == 14:
                three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[1]-3])
            elif turn_nums[0] == 13:
                three_card_wrap_combis_on_turn.append([turn_nums[0]+1, turn_nums[1]-1, turn_nums[1]-2])
                three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[1]-3])
            else:
                three_card_wrap_combis_on_turn.append([turn_nums[0]+3, turn_nums[0]+2, turn_nums[0]+1])
                three_card_wrap_combis_on_turn.append([turn_nums[0]+2, turn_nums[0]+1, turn_nums[1]-1])
                three_card_wrap_combis_on_turn.append([turn_nums[0]+1, turn_nums[1]-1, turn_nums[1]-2])
                three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[1]-3])
        if turn_nums[1] - turn_nums[2] == 1 and turn_nums[0] - turn_nums[1] > 3 and turn_nums[2] - turn_nums[3] > 3:
            # no edge case where turn_nums[1] == 14 or 13 is possible and for the above condition to hold
            three_card_wrap_combis_on_turn.append([turn_nums[1]+3, turn_nums[1]+2, turn_nums[1]+1])
            three_card_wrap_combis_on_turn.append([turn_nums[1]+2, turn_nums[1]+1, turn_nums[2]-1])
            three_card_wrap_combis_on_turn.append([turn_nums[1]+1, turn_nums[2]-1, turn_nums[2]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[2]-2, turn_nums[2]-3])
        if turn_nums[2] - turn_nums[3] == 1 and turn_nums[1] - turn_nums[2] > 3:
            three_card_wrap_combis_on_turn.append([turn_nums[2]+3, turn_nums[2]+2, turn_nums[2]+1])
            three_card_wrap_combis_on_turn.append([turn_nums[2]+2, turn_nums[2]+1, turn_nums[3]-1])
            three_card_wrap_combis_on_turn.append([turn_nums[2]+1, turn_nums[3]-1, turn_nums[3]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[3]-1, turn_nums[3]-2, turn_nums[3]-3])

        # Remove any non-realistic combis from three_card_wrap_combis_on_turn,
        # because I often reference three_card_wrap_combis_on_turn[0] in other functions
        final_three_card_wrap_combis_on_turn = []
        if three_card_wrap_combis_on_turn:
            for combi in three_card_wrap_combis_on_turn:
                if any(card > 14 for card in combi):
                    pass
                else:
                    final_three_card_wrap_combis_on_turn.append(combi)

        if not final_three_card_wrap_combis_on_turn:
            return False, []
        # Sort combis from largest to smallest
        final_three_card_wrap_combis_on_turn = sorted(final_three_card_wrap_combis_on_turn,reverse=True)
        return True, final_three_card_wrap_combis_on_turn

    #--------------------------------------------------------------------------------------------------
    """
    Above outlines everything that is possible on the turn. 
    Below, I will compare my hand to what is possible and rate how nutted my hand is on the turn.
    """

    def turned_any_houses(self):
        """
        This function will return
        1) see if board is paired on turn
        2) if so, if I have any of it and add it to the rating.

        As with all other ratings, I'll keep it as 7 and 5's.
        Where 7 is the coconuts, and 5 can vary but it is a hand with equity, BUT CAN BE DOMINATED.
        """
        turned_quads_turn1, turned_nut_house_turn1, turned_overhouse_turn1 =  False, False, False
        turned_nut_house_with_overhouse_avail_turn1, turned_second_nut_house_turn1, turned_weak_house_turn1 = False, False, False
        turned_trips_turn1, turned_underhouse_turn1 = False, False

        turned_quads_turn2, turned_nut_house_turn2, turned_overhouse_turn2 = False, False, False
        turned_nut_house_with_overhouse_avail_turn2, turned_second_nut_house_turn2, turned_weak_house_turn2 = False, False, False
        turned_trips_turn2, turned_underhouse_turn2 = False, False

        turn1_nums = [card[0] for card in self.turn1]
        turn2_nums = [card[0] for card in self.turn2]

        # Analyse whether each turn is paired and if we have anything
        # turn 1
        if self.board_pair_top_card_turn1:
            # top card paired 10 10 7 5
            if turn1_nums[1] in self.num_list and turn1_nums[2] in self.num_list:  # 10 7 in my hand
                turned_nut_house_turn1 = True
            elif turn1_nums[1] in self.num_list and turn1_nums[3] in self.num_list:  # 10 5 in my hand
                if turn1_nums[2] != turn1_nums[3]:
                    turned_second_nut_house_turn1 = True
                else:
                    turned_nut_house_turn1 = True  # nut house, 10 7 (board is 10 10 7 7 in this case)

            # 7 7 4 3, and I have 7 7 in my hand
            if turn1_nums.count(turn1_nums[0]) == 2:  # Check if I have quads, i.e. 7 7 in this case
                if self.num_list.count(turn1_nums[0]) == 2:
                    turned_quads_turn1 = True
            # 7 6 3 3 , and I have 3 3 in my hand
            if turn1_nums.count(turn1_nums[2]) == 2:
                if self.num_list.count(turn1_nums[2]) == 2:
                    turned_quads_turn1 = True
            # 7 7 7 3, and I have a 7
            if turn1_nums[0] == turn1_nums[1] == turn1_nums[2] and turn1_nums[0] in self.num_list:
                turned_quads_turn1 = True
            if turn1_nums[1] == turn1_nums[2] == turn1_nums[3] and turn1_nums[1] in self.num_list:
                turned_quads_turn1 = True

            # 7 7 4 4, and I have 7 4 in my hand
            if turn1_nums.count(turn1_nums[0]) == 2 and turn1_nums.count(turn1_nums[2]) == 2 and turn1_nums[0] != turn1_nums[2]:
                if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[2]) >= 1:
                    turned_nut_house_turn1 = True

            # trips
            if turn1_nums[1] in self.num_list:
                turned_trips_turn1 = True
            # underhouse
            if self.num_list.count(turn1_nums[2]) >= 2 or self.num_list.count(turn1_nums[3]) >= 2:
                turned_underhouse_turn1 = True
        else:
            # middle card paired  10 7 7 5
            if turn1_nums[1] == turn1_nums[2] and turn1_nums[1] != turn1_nums[0]:
                if self.num_list.count(turn1_nums[0]) >= 2:
                    turned_overhouse_turn1 = True  # overhouse, 10 10
                elif self.num_list.count(turn1_nums[1]) == 2:
                    turned_quads_turn1 = True  # quads, 7 7
                elif turn1_nums[0] in self.num_list and turn1_nums[1] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn1 = True   # house as overhouse avail, 10 7
                elif turn1_nums[1] in self.num_list and turn1_nums[3] in self.num_list:
                    turned_weak_house_turn1 = True  # lower house, 7 5
                elif turn1_nums[1] in self.num_list:  # trips
                    turned_trips_turn1 = True
                if self.num_list.count(turn1_nums[-1]) >= 2:
                    turned_underhouse_turn1 = True
                # If I have 10 and 7, and there is a 10 on the other boards too
                if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[1]) >= 1:
                    if turn2_nums.count(turn1_nums[0]) >= 1:
                        turned_nut_house_turn1 = True
            # bottom card paired  10 7 5 5
            elif turn1_nums[2] == turn1_nums[3]:
                if self.num_list.count(turn1_nums[2]) >= 2:
                    turned_quads_turn1 = True  # quads, 5 5
                elif self.num_list.count(turn1_nums[0]) >= 2:
                    turned_overhouse_turn1 = True   # overhouse, 10 10
                elif self.num_list.count(turn1_nums[1]) >= 2:
                    turned_overhouse_turn1 = True  # overhouse, 7 7
                elif turn1_nums[0] in self.num_list and turn1_nums[2] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn1 = True  # nut house with overhouse avail 10, 5
                elif turn1_nums[1] in self.num_list and turn1_nums[2] in self.num_list:
                    turned_weak_house_turn1 = True  # lower house, 7 5
                elif turn1_nums[2] in self.num_list:
                    turned_trips_turn1 = True  # trips
        # turn 2
        if self.board_pair_top_card_turn2:
            # top card paired 10 10 7 5
            if turn2_nums[1] in self.num_list and turn2_nums[2] in self.num_list:  # 10 7 in my hand
                turned_nut_house_turn2 = True
            elif turn2_nums[1] in self.num_list and turn2_nums[3] in self.num_list:  # 10 5 in my hand
                if turn2_nums[2] != turn2_nums[3]:
                    turned_second_nut_house_turn2 = True
                else:
                    turned_nut_house_turn2 = True  # nut house, 10 7 (board is 10 10 7 7 in this case)

            # 7 7 4 3, and I have 7 7 in my hand
            if turn2_nums.count(turn2_nums[0]) == 2:
                if self.num_list.count(turn2_nums[0]) == 2:
                    turned_quads_turn2 = True
            # 7 6 4 4, and I have 4 4 in my hand
            if turn2_nums.count(turn2_nums[2]) == 2:
                if self.num_list.count(turn2_nums[2]) == 2:
                    turned_quads_turn2 = True
            # 7 7 7 3, and I have a 7
            if turn2_nums[0] == turn2_nums[1] == turn2_nums[2] and turn2_nums[0] in self.num_list:
                turned_quads_turn2 = True
            if turn2_nums[1] == turn2_nums[2] == turn2_nums[3] and turn2_nums[1] in self.num_list:
                turned_quads_turn2 = True
            # 7 7 4 4, and I have 7 4 in my hand
            if turn2_nums.count(turn2_nums[0]) == 2 and turn2_nums.count(turn2_nums[2]) == 2 and turn2_nums[0] != turn2_nums[2]:
                if self.num_list.count(turn2_nums[0]) >= 1 and self.num_list.count(turn2_nums[2]) >= 1:
                    turned_nut_house_turn2 = True

            # trips
            if turn2_nums[1] in self.num_list:
                turned_trips_turn2 = True
            # underhouse
            if self.num_list.count(turn2_nums[2]) >= 2 or self.num_list.count(turn2_nums[3]) >= 2:
                turned_underhouse_turn2 = True
        else:
            # middle card paired  10 7 7 5
            if turn2_nums[1] == turn2_nums[2]:
                if self.num_list.count(turn2_nums[0]) >= 2:
                    turned_overhouse_turn2 = True  # overhouse, 10 10
                elif self.num_list.count(turn2_nums[1]) >= 2:
                    turned_quads_turn2 = True  # quads, 7 7
                elif turn2_nums[0] in self.num_list and turn2_nums[1] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn2 = True   # house as overhouse avail, 10 7
                elif turn2_nums[1] in self.num_list and turn2_nums[3] in self.num_list:
                    turned_weak_house_turn2 = True  # lower house, 7 5
                elif turn2_nums[1] in self.num_list:  # trips
                    turned_trips_turn2 = True
                if self.num_list.count(turn2_nums[-1]) >= 2:
                    turned_underhouse_turn2 = True
                if self.num_list.count(turn1_nums[0]) >= 1 and self.num_list.count(turn1_nums[1]) >= 1:
                    if turn2_nums.count(turn1_nums[0]) >= 1:
                        turned_nut_house_turn1 = True
                # If I have 10 and 7, and there is a 10 on the other boards too
                if self.num_list.count(turn2_nums[0]) >= 1 and self.num_list.count(turn2_nums[1]) >= 1:
                    if turn1_nums.count(turn2_nums[0]) >= 1:
                        turned_nut_house_turn2 = True
            # bottom card paired  10 7 5 5
            elif turn2_nums[2] == turn2_nums[3]:
                if self.num_list.count(turn2_nums[2]) >= 2:
                    turned_quads_turn2 = True  # quads, 5 5
                elif self.num_list.count(turn2_nums[0]) >= 2:
                    turned_overhouse_turn2 = True   # overhouse, 10 10
                elif self.num_list.count(turn2_nums[1]) >= 2:
                    turned_overhouse_turn2 = True  # overhouse, 7 7
                elif turn2_nums[0] in self.num_list and turn2_nums[2] in self.num_list:
                    turned_nut_house_with_overhouse_avail_turn2 = True  # nut house with overhouse avail 10, 5
                elif turn2_nums[1] in self.num_list and turn2_nums[2] in self.num_list:
                    turned_weak_house_turn2 = True  # lower house, 7 5
                elif turn2_nums[2] in self.num_list:
                    turned_trips_turn2 = True  # trips

        # Nullification if I have a stronger boat I null out the weaker one
        if turned_quads_turn1:
            turned_weak_house_turn1, turned_nut_house_with_overhouse_avail_turn1, turned_second_nut_house_turn1,\
            turned_overhouse_turn1, turned_underhouse_turn1, turned_nut_house_turn1, turned_trips_turn1 = False, False, False, False, False, False, False
        if turned_nut_house_turn1:
            turned_weak_house_turn1, turned_second_nut_house_turn1 = False, False
        if turned_quads_turn2:
            turned_weak_house_turn2, turned_nut_house_with_overhouse_avail_turn2, turned_second_nut_house_turn2,\
            turned_overhouse_turn2, turned_underhouse_turn2, turned_nut_house_turn2, turned_trips_turn2 = False, False, False, False, False, False, False
        if turned_nut_house_turn2:
            turned_weak_house_turn2, turned_second_nut_house_turn2 = False, False

        turned_trips_turn1 = False if any([turned_weak_house_turn1, turned_nut_house_with_overhouse_avail_turn1,turned_second_nut_house_turn1,
                turned_overhouse_turn1, turned_quads_turn1, turned_underhouse_turn1, turned_nut_house_turn1]) else turned_trips_turn1

        turned_trips_turn2 = False if any([turned_weak_house_turn2, turned_nut_house_with_overhouse_avail_turn2,turned_second_nut_house_turn2,
                turned_overhouse_turn2, turned_quads_turn2, turned_underhouse_turn2, turned_nut_house_turn2]) else turned_trips_turn2

        return turned_quads_turn1, turned_nut_house_turn1, turned_overhouse_turn1, turned_nut_house_with_overhouse_avail_turn1, \
               turned_second_nut_house_turn1, turned_weak_house_turn1, turned_trips_turn1, turned_underhouse_turn1, \
               turned_quads_turn2, turned_nut_house_turn2, turned_overhouse_turn2, turned_nut_house_with_overhouse_avail_turn2, \
               turned_second_nut_house_turn2, turned_weak_house_turn2, turned_trips_turn2, turned_underhouse_turn2

    def did_i_turn_any_flush(self):
        """
        This function will:
        1) see if either board has a completed flush
        2) if so, if I have any of it and add it to the rating.

        Nut flush will rate it a 7 of course, ever other flush will be rated 5.
        Might be worth making a list of higher flushes and rate them 6, but not sure as I only want to
        play nuts, esp with flush.
        """
        turned_nut_flush_turn1 = False
        turned_some_flush_turn1 = False
        turned_nut_flush_turn2 = False
        turned_some_flush_turn2 = False
        turned_second_nut_flush_turn1 = False
        turned_second_nut_flush_turn2 = False
        # Check if I have nut flush
        my_hand = list(zip(self.num_list, self.suit_list))
        if self.did_flush_completed_on_turn1:
            if (self.nut_flush_nums_turn1, self.nut_flush_suit_turn1) in my_hand:
                turned_nut_flush_turn1 = True
            elif self.suit_list.count(self.nut_flush_suit_turn1) >= 2:
                turned_some_flush_turn1 = True
        if self.did_flush_completed_on_turn2:
            if (self.nut_flush_nums_turn2, self.nut_flush_suit_turn2) in my_hand:
                turned_nut_flush_turn2 = True
            elif self.suit_list.count(self.nut_flush_suit_turn2) >= 2:
                turned_some_flush_turn2 = True

        # Check if I have second nut flush
        if self.did_flush_completed_on_turn1:
            if (self.second_nut_flush_nums_turn1, self.nut_flush_suit_turn1) in my_hand:
                turned_second_nut_flush_turn1 = True
        if self.did_flush_completed_on_turn2:
            if (self.second_nut_flush_nums_turn2, self.nut_flush_suit_turn2) in my_hand:
                turned_second_nut_flush_turn2 = True

        # Check if I actually have the flush and not just the nut flush card!
        if self.suit_list.count(self.nut_flush_suit_turn1) < 2:
            turned_nut_flush_turn1, turned_some_flush_turn1, turned_second_nut_flush_turn1 = False, False, False
        if self.suit_list.count(self.nut_flush_suit_turn2) < 2:
            turned_nut_flush_turn2, turned_some_flush_turn2, turned_second_nut_flush_turn2 = False, False, False

        # Nullification: if board is paired, rate flush as None
        if self.did_board_pair_on_turn1:
            turned_nut_flush_turn1, turned_some_flush_turn1 = False, False
        if self.did_board_pair_on_turn2:
            turned_nut_flush_turn2, turned_some_flush_turn2 = False, False

        return (turned_nut_flush_turn1, turned_some_flush_turn1, turned_nut_flush_turn2, turned_some_flush_turn2,
                turned_second_nut_flush_turn1, turned_second_nut_flush_turn2)

    def turned_second_nut_straight_turn(self):
        turned_second_nut_straight_turn1 = False
        turned_second_nut_straight_turn2 = False

        if len(self.two_card_combi_completing_straight_on_turn1) >= 2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn1[1]):
                turned_second_nut_straight_turn1 = True
        if len(self.two_card_combi_completing_straight_on_turn2) >= 2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn2[1]):
                turned_second_nut_straight_turn2 = True
        return turned_second_nut_straight_turn1, turned_second_nut_straight_turn2


    def did_i_turn_any_straight(self):
        """
        This function will simply return if I have turned the nut straight or some straight on the turn.

        Food for thought:
        N.B. One thing to consider is that if there is a flush draw on board it is actually not bad, because others
        may be just drawing to the flush only and not have the straight, in which case I am DOMINATING.
        So having just the straight is strong, especially with one card to come. Matters a lot what I have on other board.

        N.B. In this function, where I check if any two_card combis are in my hand, if a two_card_combi consists of
        # a 1, I will check if I have a 14 in my hand, because this is a 1!
        """
        turned_nut_straight_turn1 = False
        turned_some_straight_turn1 = False
        turned_nut_straight_turn2 = False
        turned_some_straight_turn2 = False

        # turn 1
        if self.did_straight_complete_on_turn1:
            # temporarily add a 1 to self.num_list if i have a 14 in my hand
            # taking it out at the end of this function
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn1:
                if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn1[0]):
                    turned_nut_straight_turn1 = True
                else:
                    if len(self.two_card_combi_completing_straight_on_turn1) >= 2:
                        for two_card_combi in self.two_card_combi_completing_straight_on_turn1[1:]:
                            if all(card in self.num_list for card in two_card_combi):
                                turned_some_straight_turn1 = True
        # turn 2
        if self.did_straight_complete_on_turn2:
            # temporarily add a 1 to self.num_list if i have a 14 in my hand
            # taking it out at the end of this function
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn2:
                if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn2[0]):
                    turned_nut_straight_turn2 = True
                else:
                    if len(self.two_card_combi_completing_straight_on_turn2) >= 2:
                        for two_card_combi in self.two_card_combi_completing_straight_on_turn2[1:]:
                            if all(card in self.num_list for card in two_card_combi):
                                turned_some_straight_turn2 = True

        # NULLIFICATION: if board paired or flush completed , if so rate made straight as 0
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turned_nut_straight_turn1, turned_some_straight_turn1 = False, False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turned_nut_straight_turn2, turned_some_straight_turn2 = False, False

        if 1 in self.num_list:
            self.num_list.remove(1)

        return turned_nut_straight_turn1, turned_some_straight_turn1, turned_nut_straight_turn2, turned_some_straight_turn2

    def top_two_pair_or_two_pair_with_top_pair(self):
        """
        Returns True if I have top two pair.
        """
        turn1_top_two_pair_in_my_hand = False
        turn2_top_two_pair_in_my_hand = False

        # check for top two pair
        turn1_nums = sorted(list(set(self.turn1_nums)), reverse=True)
        turn2_nums = sorted(list(set(self.turn2_nums)), reverse=True)

        if len(turn1_nums) >= 2:
            turn1_top_two_pair_in_my_hand = True if turn1_nums[0] in self.num_list and turn1_nums[1] in self.num_list else False
        if len(turn2_nums) >= 2:
            turn2_top_two_pair_in_my_hand = True if turn2_nums[0] in self.num_list and turn2_nums[1] in self.num_list else False

        # check for top pair with any other pair
        turn1_top_pair_with_another_pair_in_my_hand = True if any(card in self.num_list for card in turn1_nums[1:]) and self.turn1_nums[0] in self.num_list else False
        turn2_top_pair_with_another_pair_in_my_hand = True if any(card in self.num_list for card in turn2_nums[1:]) and self.turn2_nums[0] in self.num_list else False

        # Nullify two pair if board is paired or flush completed or straight completed
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1:
            turn1_top_two_pair_in_my_hand = False
            turn1_top_pair_with_another_pair_in_my_hand = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2:
            turn2_top_two_pair_in_my_hand = False
            turn2_top_pair_with_another_pair_in_my_hand = False

        # turn1_top_pair_with_another_pair_in_my_hand = False if turn1_top_two_pair_in_my_hand else turn1_top_pair_with_another_pair_in_my_hand
        # turn2_top_pair_with_another_pair_in_my_hand = False if turn2_top_two_pair_in_my_hand else turn2_top_pair_with_another_pair_in_my_hand

        return turn1_top_two_pair_in_my_hand, turn2_top_two_pair_in_my_hand, turn1_top_pair_with_another_pair_in_my_hand, turn2_top_pair_with_another_pair_in_my_hand

    def any_two_pair_on_turn(self):
        """Returns if I have two pair on either Turns.
        Also return if I have two pair with A or K as the highest card."""
        num_list_set = set(self.num_list)
        turn1_nums_set = set([card[0] for card in self.turn1])
        turn2_nums_set = set([card[0] for card in self.turn2])
        any_two_pair_turn1 = True if len(turn1_nums_set.intersection(num_list_set)) >= 2 else False
        any_two_pair_turn2 = True if len(turn2_nums_set.intersection(num_list_set)) >= 2 else False

        any_two_pair_with_A_or_K_top_card_turn1 = False
        any_two_pair_with_A_or_K_top_card_turn2 = False

        if (14 in turn1_nums_set and 14 in self.num_list) or (13 in turn1_nums_set and 13 in self.num_list and 14 not in turn1_nums_set):
            if any_two_pair_turn1:
                any_two_pair_with_A_or_K_top_card_turn1 = True
        if (14 in turn2_nums_set and 14 in self.num_list) or (13 in turn2_nums_set and 13 in self.num_list and 14 not in turn1_nums_set):
            if any_two_pair_turn2:
                any_two_pair_with_A_or_K_top_card_turn2 = True

        return any_two_pair_turn1, any_two_pair_turn2, any_two_pair_with_A_or_K_top_card_turn1, any_two_pair_with_A_or_K_top_card_turn2

    def AKQJ10_nut_straight_in_my_hand_turn(self):
        # N.B. Nullification is done when generating the two card completing combis, so no need to do it here
        AKQJ10_nut_straight_in_my_hand_turn1 = False
        AKQJ10_nut_straight_in_my_hand_turn2 = False

        if self.two_cards_completing_AKQJ10_straight_turn1:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_cards_completing_AKQJ10_straight_turn1):
                AKQJ10_nut_straight_in_my_hand_turn1 = True
        if self.two_cards_completing_AKQJ10_straight_turn2:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_cards_completing_AKQJ10_straight_turn2):
                AKQJ10_nut_straight_in_my_hand_turn2 = True

        return AKQJ10_nut_straight_in_my_hand_turn1, AKQJ10_nut_straight_in_my_hand_turn2

    def nut_wrap_or_any_wrap_in_my_hand_turn(self):
        """Returns if I have the nut wrap or any wrap on the turn"""
        nut_wrap_in_my_hand_turn1 = False
        any_wrap_in_my_hand_turn1 = False
        nut_wrap_in_my_hand_turn2 = False
        any_wrap_in_my_hand_turn2 = False

        if self.list_of_all_three_card_wrap_combi_turn1:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn1[0]):
                nut_wrap_in_my_hand_turn1 = True
            elif any(all(card in self.num_list for card in wrap) for wrap in self.list_of_all_three_card_wrap_combi_turn1):
                any_wrap_in_my_hand_turn1 = True
        if self.list_of_all_three_card_wrap_combi_turn2:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn2[0]):
                nut_wrap_in_my_hand_turn2 = True
            elif any(all(card in self.num_list for card in wrap) for wrap in self.list_of_all_three_card_wrap_combi_turn2):
                any_wrap_in_my_hand_turn2 = True

        # Nullification if board paired or flush completed, if so rate wrap draw as None
        nut_wrap_in_my_hand_turn1 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1) else nut_wrap_in_my_hand_turn1
        any_wrap_in_my_hand_turn1 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1) else any_wrap_in_my_hand_turn1
        nut_wrap_in_my_hand_turn2 = False if (self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2) else nut_wrap_in_my_hand_turn2
        any_wrap_in_my_hand_turn2 = False if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1) else any_wrap_in_my_hand_turn2

        # any_wrap_in_my_hand_turn1 = True if nut_wrap_in_my_hand_turn1 else any_wrap_in_my_hand_turn1
        # any_wrap_in_my_hand_turn2 = True if nut_wrap_in_my_hand_turn2 else any_wrap_in_my_hand_turn2
        return nut_wrap_in_my_hand_turn1, nut_wrap_in_my_hand_turn2, any_wrap_in_my_hand_turn1, any_wrap_in_my_hand_turn2

    def set_on_turn(self):
        """
        Returns if we have top set or some set on either turns.
        Also checks that board is not paired, if it is then no set, as it will be a house/trips, which is considered elsewhere.

        N.B. If I have top set, I will set some set to True as well, because I use this in other functions.
        And I would want top set to mark some set as true in those cases.
        """
        turned_some_set_turn1 = False
        turned_some_set_turn2 = False
        turned_top_set_turn1 = False
        turned_top_set_turn2 = False
        turn1_unique_nums = sorted(list(set([card[0] for card in self.turn1])), reverse=True)
        turn2_unique_nums = sorted(list(set([card[0] for card in self.turn2])), reverse=True)

        # if turn is paired then set is nullified
        if not self.did_board_pair_on_turn1:
            turned_top_set_turn1 = True if self.num_list.count(turn1_unique_nums[0]) >= 2 else False
            for num in turn1_unique_nums:
                if self.num_list.count(num) >= 2:
                    turned_some_set_turn1 = True
                    break
        if not self.did_board_pair_on_turn2:
            turned_top_set_turn2 = True if self.num_list.count(turn2_unique_nums[0]) >= 2 else False
            for num in turn2_unique_nums:
                if self.num_list.count(num) >= 2:
                    turned_some_set_turn2 = True
                    break

        return turned_top_set_turn1, turned_top_set_turn2, turned_some_set_turn1, turned_some_set_turn2

    def top_set_no_made_straight_or_flush_turn(self):
        turned_top_set_no_made_straight_or_flush_turn1 = False
        turned_some_set_no_made_straight_or_flush_turn1 = False
        turned_top_set_no_made_straight_or_flush_turn2 = False
        turned_some_set_no_made_straight_or_flush_turn2 = False

        if self.turned_top_set_turn1 and not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            turned_top_set_no_made_straight_or_flush_turn1 = True
        if self.turned_top_set_turn2 and not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            turned_top_set_no_made_straight_or_flush_turn2 = True
        if self.turned_some_set_turn1 and not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            turned_some_set_no_made_straight_or_flush_turn1 = True
        if self.turned_some_set_turn2 and not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            turned_some_set_no_made_straight_or_flush_turn2 = True

        if self.did_board_pair_on_turn1:
            turned_top_set_no_made_straight_or_flush_turn1, turned_some_set_no_made_straight_or_flush_turn1 = False, False
        if self.did_board_pair_on_turn2:
            turned_top_set_no_made_straight_or_flush_turn2, turned_some_set_no_made_straight_or_flush_turn2 = False, False

        return (turned_top_set_no_made_straight_or_flush_turn1, turned_some_set_no_made_straight_or_flush_turn1,
                turned_top_set_no_made_straight_or_flush_turn2, turned_some_set_no_made_straight_or_flush_turn2)

    def turned_flush_draw_on_turn(self):
        """
        This function will return:
        If I have the nut flush draw or some flush draw.
        """
        turned_nut_flush_draw_on_turn1 = False
        turned_nut_flush_draw_on_turn2 = False
        turned_some_flush_draw_on_turn1 = False
        turned_some_flush_draw_on_turn2 = False

        my_hand = list(map(list, zip(self.num_list, self.suit_list)))  # [[10, 'S'], [7, 'C'], ...]

        if self.is_flush_draw_on_turn1:
            if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn1[0][1]) >= 2:  # points to flush draw suit
                if self.list_of_nut_flush_draw_num_suit_on_turn1[0] in my_hand:
                    turned_nut_flush_draw_on_turn1 = True
                else:
                    turned_some_flush_draw_on_turn1 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2:
                if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn1[1][1]) >= 2:  # points to flush draw suit
                    if self.list_of_nut_flush_draw_num_suit_on_turn1[1] in my_hand:
                        turned_nut_flush_draw_on_turn1 = True
                    else:
                        turned_some_flush_draw_on_turn1 = True

        if self.is_flush_draw_on_turn2:
            if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn2[0][1]) >= 2:  # points to flush draw suit
                if self.list_of_nut_flush_draw_num_suit_on_turn2[0] in my_hand:
                    turned_nut_flush_draw_on_turn2 = True
                else:
                    turned_some_flush_draw_on_turn2 = True
            if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2:
                if self.suit_list.count(self.list_of_nut_flush_draw_num_suit_on_turn2[1][1]) >= 2:  # points to flush draw suit
                    if self.list_of_nut_flush_draw_num_suit_on_turn2[1] in my_hand:
                        turned_nut_flush_draw_on_turn2 = True
                    else:
                        turned_some_flush_draw_on_turn2 = True

        # Nullify if board paired or flush completed!
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turned_nut_flush_draw_on_turn1 = False
            turned_some_flush_draw_on_turn1 = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turned_nut_flush_draw_on_turn2 = False
            turned_some_flush_draw_on_turn2 = False

        # need this for other functions, nut flush draw should mark some flush draw be True as well
        turned_some_flush_draw_on_turn1 = True if turned_nut_flush_draw_on_turn1 else turned_some_flush_draw_on_turn1
        turned_some_flush_draw_on_turn2 = True if turned_nut_flush_draw_on_turn2 else turned_some_flush_draw_on_turn2

        return turned_nut_flush_draw_on_turn1, turned_nut_flush_draw_on_turn2, turned_some_flush_draw_on_turn1, turned_some_flush_draw_on_turn2

    def combo_draw(self):
        """
        """
        # Wrap + flush draw
        turned_nut_flush_nut_wrap_turn1 = False
        turned_nut_flush_some_wrap_turn1 = False
        turned_some_flush_nut_wrap_turn1 = False
        turned_some_flush_some_wrap_turn1 = False
        turned_nut_flush_nut_wrap_turn2 = False
        turned_nut_flush_some_wrap_turn2 = False
        turned_some_flush_nut_wrap_turn2 = False
        turned_some_flush_some_wrap_turn2 = False
        
        # flush draw + set or two pair
        turned_nut_flush_top_set_turn1 = False
        turned_nut_flush_some_set_turn1 = False
        turned_nut_flush_top_two_pair_turn1 = False
        turned_some_flush_top_two_pair_turn1 = False
        turned_nut_flush_top_set_turn2 = False
        turned_nut_flush_some_set_turn2 = False
        turned_nut_flush_top_two_pair_turn2 = False
        turned_some_flush_top_two_pair_turn2 = False
        
        # flush + wrap combo draws 
        if self.turned_nut_flush_draw_on_turn1 and self.turned_nut_wrap_draw_turn1:
            turned_nut_flush_nut_wrap_turn1 = True
        if self.turned_nut_flush_draw_on_turn1 and self.turned_some_wrap_draw_turn1:
            turned_nut_flush_some_wrap_turn1 = True
        if self.turned_some_flush_draw_on_turn1 and self.turned_some_wrap_draw_turn1:
            turned_some_flush_nut_wrap_turn1 = True
        if self.turned_some_flush_draw_on_turn1 and self.turned_nut_wrap_draw_turn1:
            turned_some_flush_some_wrap_turn1 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_nut_wrap_draw_turn2:
            turned_nut_flush_nut_wrap_turn2 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_some_wrap_draw_turn2:
            turned_nut_flush_some_wrap_turn2 = True
        if self.turned_some_flush_draw_on_turn2 and self.turned_some_wrap_draw_turn2:
            turned_some_flush_nut_wrap_turn2 = True
        if self.turned_some_flush_draw_on_turn2 and self.turned_nut_wrap_draw_turn2:
            turned_some_flush_some_wrap_turn2 = True

        # flush + set combo draws
        if self.turned_nut_flush_draw_on_turn1 and self.turned_top_set_turn1:
            turned_nut_flush_top_set_turn1 = True
        if self.turned_nut_flush_draw_on_turn1 and self.turned_some_set_turn1:
            turned_nut_flush_some_set_turn1 = True
        if self.turned_nut_flush_draw_on_turn1 and self.turned_top_two_pair_turn1:
            turned_nut_flush_top_two_pair_turn1 = True
        if self.turned_some_flush_draw_on_turn1 and self.turned_top_two_pair_turn1:
            turned_some_flush_top_two_pair_turn1 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_top_set_turn2:
            turned_nut_flush_top_set_turn2 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_some_set_turn2:
            turned_nut_flush_some_set_turn2 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_top_two_pair_turn2:
            turned_nut_flush_top_two_pair_turn2 = True
        if self.turned_some_flush_draw_on_turn2 and self.turned_top_two_pair_turn2:
            turned_some_flush_top_two_pair_turn2 = True
        
        # N.B. No need to nullify the above, because the individuals are already nullified!

        return turned_nut_flush_nut_wrap_turn1, turned_nut_flush_some_wrap_turn1, turned_some_flush_nut_wrap_turn1, turned_some_flush_some_wrap_turn1, turned_nut_flush_nut_wrap_turn2, \
               turned_nut_flush_some_wrap_turn2, turned_some_flush_nut_wrap_turn2, turned_some_flush_some_wrap_turn2, turned_nut_flush_top_set_turn1, turned_nut_flush_some_set_turn1, \
               turned_nut_flush_top_two_pair_turn1, turned_some_flush_top_two_pair_turn1, turned_nut_flush_top_set_turn2, turned_nut_flush_some_set_turn2, turned_nut_flush_top_two_pair_turn2, \
               turned_some_flush_top_two_pair_turn2

    def is_straight_flush_on_turn(self):
        straight_flush_turn1 = False
        straight_flush_turn2 = False
        num_suit_list_combined = list(map(list, zip(self.num_list, self.suit_list)))
        for two_card_combi in self.two_card_straight_flush_on_turn_combis:  # [[8, 'C'], [7, 'C']]
            if all(combi in num_suit_list_combined for combi in two_card_combi):
                straight_flush_turn1, straight_flush_turn2 = True, True
        return straight_flush_turn1, straight_flush_turn2

    def turned_set_with_something_completed(self):
        turned_top_set_with_something_completed_turn1 = False
        turned_some_set_with_something_completed_turn1 = False
        turned_top_set_with_something_completed_turn2 = False
        turned_some_set_with_something_completed_turn2 = False

        if self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1:
            if self.turned_top_set_turn1:
                turned_top_set_with_something_completed_turn1 = True
            if self.turned_some_set_turn1:
                turned_some_set_with_something_completed_turn1 = True
        if self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2:
            if self.turned_top_set_turn2:
                turned_top_set_with_something_completed_turn2 = True
            if self.turned_some_set_turn2:
                turned_some_set_with_something_completed_turn2 = True

        # Board pair is nullified in set functions
        return (turned_top_set_with_something_completed_turn1, turned_some_set_with_something_completed_turn1,
                turned_top_set_with_something_completed_turn2, turned_some_set_with_something_completed_turn2)

    def turned_nut_flush_draw_any_wrap(self):
        turned_nut_flush_draw_any_wrap_turn1 = True if self.turned_nut_flush_draw_on_turn1 and self.turned_some_wrap_draw_turn1 else False
        turned_nut_flush_draw_any_wrap_turn2 = True if self.turned_nut_flush_draw_on_turn2 and self.turned_some_wrap_draw_turn2 else False

        # No need to nullify - it is done in the individual parts function!
        return turned_nut_flush_draw_any_wrap_turn1, turned_nut_flush_draw_any_wrap_turn2

    def turned_top_set_some_flush_draw_turn(self):
        turned_top_set_some_flush_draw_turn1 = True if self.turned_top_set_turn1 and self.turned_some_flush_draw_on_turn1 else False
        turned_top_set_some_flush_draw_turn2 = True if self.turned_top_set_turn2 and self.turned_some_flush_draw_on_turn2 else False
        return turned_top_set_some_flush_draw_turn1, turned_top_set_some_flush_draw_turn2

    def nut_flush_draw_both_turns_different_suit(self):
        """Returns True if I have two nut flush draws on a given turn"""
        num_suit_list = list(map(list,zip(self.num_list, self.suit_list)))
        turned_double_nut_flush_draw_turn1 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn1) == 2 and all(combi in num_suit_list for combi in self.list_of_nut_flush_draw_num_suit_on_turn1) else False
        turned_double_nut_flush_draw_turn2 = True if len(self.list_of_nut_flush_draw_num_suit_on_turn2) == 2 and all(combi in num_suit_list for combi in self.list_of_nut_flush_draw_num_suit_on_turn2) else False

        # Nullify if board paired
        turned_double_nut_flush_draw_turn1 = False if self.did_board_pair_on_turn1 else turned_double_nut_flush_draw_turn1
        turned_double_nut_flush_draw_turn2 = False if self.did_board_pair_on_turn2 else turned_double_nut_flush_draw_turn2
        return turned_double_nut_flush_draw_turn1, turned_double_nut_flush_draw_turn2

    def nut_flush_draw_top_set_straight_completed(self):
        turned_nut_flush_draw_top_set_straight_completed_turn1 = False
        turned_nut_flush_draw_top_set_straight_completed_turn2 = False
        if self.turned_nut_flush_draw_on_turn1 and self.turned_top_set_turn1:
            if self.did_straight_complete_on_turn1:
                turned_nut_flush_draw_top_set_straight_completed_turn1 = True
        if self.turned_nut_flush_draw_on_turn2 and self.turned_top_set_turn2:
            if self.did_straight_complete_on_turn2:
               turned_nut_flush_draw_top_set_straight_completed_turn2 = True
        return turned_nut_flush_draw_top_set_straight_completed_turn1, turned_nut_flush_draw_top_set_straight_completed_turn2

    def top_set_some_flush_draw_straight_completed(self):
        top_set_some_flush_draw_straight_completed_turn1 = True if self.turned_top_set_turn1 and self.turned_some_flush_draw_on_turn1 and self.did_straight_complete_on_turn1 else False
        top_set_some_flush_draw_straight_completed_turn2 = True if self.turned_top_set_turn2 and self.turned_some_flush_draw_on_turn2 and self.did_straight_complete_on_turn2 else False
        return top_set_some_flush_draw_straight_completed_turn1, top_set_some_flush_draw_straight_completed_turn2

    def nut_flush_or_wrap_draw_with_set_or_two_pair(self):
        # N.B. Nullification I'm pretty sure are done in the individual functions, so no need to do it here!
        turned_nut_flush_draw_some_set_no_straight_compl_turn1 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = False
        turned_nut_wrap_draw_some_set_turn1 = False
        turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = False

        turned_nut_flush_draw_some_set_no_straight_compl_turn2 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = False
        turned_nut_wrap_draw_some_set_turn2 = False
        turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = False

        # nut flush draw with some set and straight completed, OR with top two pair/top pair with another pair instead of set
        turned_nut_flush_draw_some_set_with_straight_compl_turn1 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = False
        turned_nut_flush_draw_some_set_with_straight_compl_turn2 = False
        turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = False
        # turn 1
        if self.turned_nut_flush_draw_on_turn1 and self.turned_some_set_turn1:
            if not self.did_straight_complete_on_turn1:
                turned_nut_flush_draw_some_set_no_straight_compl_turn1 = True
            else:
                turned_nut_flush_draw_some_set_with_straight_compl_turn1 = True
        if self.turned_nut_flush_draw_on_turn1:
            if self.turned_top_two_pair_turn1 or self.turned_two_pair_with_top_pair_turn1:
                if not self.did_straight_complete_on_turn1:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1 = True
                else:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1 = True
        if self.turned_nut_wrap_draw_turn1 and self.turned_some_set_turn1:
            turned_nut_wrap_draw_some_set_turn1 = True  ######
        if self.turned_nut_wrap_draw_turn1:
            if self.turned_top_two_pair_turn1 or self.turned_two_pair_with_top_pair_turn1:
                turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1 = True

        # turn 2
        if self.turned_nut_flush_draw_on_turn2 and self.turned_some_set_turn2:
            if not self.did_straight_complete_on_turn2:
                turned_nut_flush_draw_some_set_no_straight_compl_turn2 = True
            else:
                turned_nut_flush_draw_some_set_with_straight_compl_turn2 = True
        if self.turned_nut_flush_draw_on_turn2:
            if self.turned_top_two_pair_turn2 or self.turned_two_pair_with_top_pair_turn2:
                if not self.did_straight_complete_on_turn2:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2 = True
                else:
                    turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2 = True
        if self.turned_nut_wrap_draw_turn2 and self.turned_some_set_turn2:
            turned_nut_wrap_draw_some_set_turn2 = True
        if self.turned_nut_wrap_draw_turn2:
            if self.turned_top_two_pair_turn2 or self.turned_two_pair_with_top_pair_turn2:
                turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2 = True

        actual = turned_nut_flush_draw_some_set_no_straight_compl_turn1, turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn1, \
               turned_nut_wrap_draw_some_set_turn1, turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn1, turned_nut_flush_draw_some_set_no_straight_compl_turn2, \
               turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_no_straight_compl_turn2, turned_nut_wrap_draw_some_set_turn2, turned_nut_wrap_draw_top_two_pair_or_top_pair_with_any_turn2, \
               turned_nut_flush_draw_some_set_with_straight_compl_turn1, turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn1, turned_nut_flush_draw_some_set_with_straight_compl_turn2, \
               turned_nut_flush_draw_top_two_pair_or_top_pair_with_any_with_straight_compl_turn2

        return actual

    def turned_any_wrap_and_any_flush_draw(self):
        
        turned_any_wrap_and_any_flush_gen_turn1 = True if self.turned_some_wrap_draw_turn1 and self.turned_some_flush_draw_on_turn1 else False
        turned_any_wrap_and_any_flush_gen_turn2 = True if self.turned_some_wrap_draw_turn2 and self.turned_some_flush_draw_on_turn2 else False

        # no need to Nullify, individual bits nullified in their functions already
        return turned_any_wrap_and_any_flush_gen_turn1, turned_any_wrap_and_any_flush_gen_turn2
