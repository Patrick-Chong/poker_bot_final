import logging
from collections import Counter
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)

class FlopHelper:
    # Note this class can and should be used on the turn and river too!
    def __init__(self, num_list, suit_list, flop1, flop2):
        self.flop1 = flop1
        self.flop2 = flop2
        self.flop1_nums = [card[0] for card in flop1]
        self.flop2_nums = [card[0] for card in flop2]
        self.flop1_suit = [card[1] for card in flop1]
        self.flop2_suit = [card[1] for card in flop2]
        # self.flop1 = [[14, 'S'], [6, 'S'], [5, 'C']]
        self.num_list = num_list
        self.suit_list = suit_list

        # ANYTHING COMPLETED ON FLOP (board_pair, flush, or straight)
        # Is the board paired on either flops
        self.is_any_board_paired_on_flop_generator = self.is_any_board_paired_on_flop()
        self.is_board_paired_on_flop1 = self.is_any_board_paired_on_flop_generator[0]
        self.high_or_low_paired_board_flop1 = self.is_any_board_paired_on_flop_generator[1]
        self.paired_num_flop1 = self.is_any_board_paired_on_flop_generator[2]
        self.is_board_paired_on_flop2 = self.is_any_board_paired_on_flop_generator[3]
        self.high_or_low_paired_board_flop2 = self.is_any_board_paired_on_flop_generator[4]
        self.paired_num_flop2 = self.is_any_board_paired_on_flop_generator[5]

        self.is_board_paired_with_all_nums_ten_or_higher_flop_gen = self.is_board_paired_with_all_nums_ten_or_higher_flop()
        self.is_board_paired_with_all_nums_ten_or_higher_flop1 = self.is_board_paired_with_all_nums_ten_or_higher_flop_gen[0]
        self.is_board_paired_with_all_nums_ten_or_higher_flop2 = self.is_board_paired_with_all_nums_ten_or_higher_flop_gen[1]

        # Covers both high and low flop paired
        self.is_board_paired_on_flop_with_paired_card_on_other_flop = self.board_paired_on_flop_with_paired_card_on_other_flop()
        self.is_board_paired_on_flop1_with_paired_card_on_of = self.is_board_paired_on_flop_with_paired_card_on_other_flop[0]
        self.is_board_paired_on_flop2_with_paired_card_on_of = self.is_board_paired_on_flop_with_paired_card_on_other_flop[1]

        # Is there a made flush on either flops
        self.made_flush_on_flop_generator = self.made_flush_on_flop()
        self.is_flush_completed_on_flop1 = self.made_flush_on_flop_generator[0]
        self.is_flush_completed_on_flop2 = self.made_flush_on_flop_generator[1]
        self.nut_flush_nums_flop1 = self.made_flush_on_flop_generator[2]
        self.nut_flush_suit_flop1 = self.made_flush_on_flop_generator[3]
        self.nut_flush_nums_flop2 = self.made_flush_on_flop_generator[4]
        self.nut_flush_suit_flop2 = self.made_flush_on_flop_generator[5]

        self.second_nut_flush_check_on_flop_generator = self.made_second_nut_flush_on_flop()
        self.second_nut_flush_nums_flop1 = self.second_nut_flush_check_on_flop_generator[0]
        self.second_nut_flush_suit_flop1 = self.second_nut_flush_check_on_flop_generator[1]
        self.second_nut_flush_nums_flop2 = self.second_nut_flush_check_on_flop_generator[2]
        self.second_nut_flush_suit_flop2 = self.second_nut_flush_check_on_flop_generator[3]

        # Is there a made straight on either flops
        self.made_straight_on_flop_generator = self.made_straight_on_flop()
        self.is_straight_completed_on_flop1 = self.made_straight_on_flop_generator[0]
        self.two_card_combis_that_complete_the_straight_on_flop1 = self.made_straight_on_flop_generator[1]
        self.open_or_closed_straight_flop1 = self.made_straight_on_flop_generator[2]  # open: 2,5,6  ; closed: 2 3 6
        self.is_straight_completed_on_flop2 = self.made_straight_on_flop_generator[3]
        self.two_card_combis_that_complete_the_straight_on_flop2 = self.made_straight_on_flop_generator[4]
        self.open_or_closed_straight_flop2 = self.made_straight_on_flop_generator[5]  # open: 2,5,6  ; closed: 2 3 6

        # One num shared between both nut straight on flop
        # inspiration: snips_scenario5
        self.is_there_num_shared_both_nut_straights_on_flop = self.nut_straight_num_shared()
        self.one_num_shared_by_nut_straights = self.is_there_num_shared_both_nut_straights_on_flop[0]
        self.num_that_is_in_both_nut_straights = self.is_there_num_shared_both_nut_straights_on_flop[1]

        # Inspo: bot_run119_scenario3 /dr16_scenario2
        self.A2345_straight_completed = self.A2345_straight_completed_on_flop()
        self.A2345_straight_completed_flop1 = self.A2345_straight_completed[0]
        self.A2345_straight_completed_flop2 = self.A2345_straight_completed[1]

        ############ DRAWS AVAILABLE ON FLOP (flush, wrap, straight)  ################
        # Is there a flush draw on flop
        self.flush_draw_on_flop_generator = self.flush_draw_on_flop()
        self.is_flush_draw_on_flop1 = self.flush_draw_on_flop_generator[0]
        self.nut_flush_draw_nums_on_flop1 = self.flush_draw_on_flop_generator[1]
        self.nut_flush_draw_suit_on_flop1 = self.flush_draw_on_flop_generator[2]
        self.is_flush_draw_on_flop2 = self.flush_draw_on_flop_generator[3]
        self.nut_flush_draw_nums_on_flop2 = self.flush_draw_on_flop_generator[4]
        self.nut_flush_draw_suit_on_flop2 = self.flush_draw_on_flop_generator[5]

        self.second_and_third_nut_flush_draw_generator = self.second_and_third_nut_flush_draw()
        self.second_nut_flush_draw_nums_flop1 = self.second_and_third_nut_flush_draw_generator[0]
        self.second_nut_flush_draw_suit_flop1 = self.nut_flush_draw_suit_on_flop1
        self.second_nut_flush_draw_nums_flop2 = self.second_and_third_nut_flush_draw_generator[1]
        self.second_nut_flush_draw_suit_flop2 = self.nut_flush_draw_suit_on_flop2
        self.third_nut_flush_draw_nums_flop1 = self.second_and_third_nut_flush_draw_generator[2]
        self.third_nut_flush_draw_suit_flop1 = self.nut_flush_draw_suit_on_flop1
        self.third_nut_flush_draw_nums_flop2 = self.second_and_third_nut_flush_draw_generator[3]
        self.third_nut_flush_draw_suit_flop2 = self.nut_flush_draw_suit_on_flop2

        # Is there a wrap draw on either flops
        # N.B. The wrap draw below account for the fact that if straight is completed;
        # in that case it will only contain higher wrap draws to the straight if available.
        self.wrap_draw_on_flop_generator = self.wrap_draw_on_flop()
        self.is_wrap_draw_on_flop1 = self.wrap_draw_on_flop_generator[0]
        self.three_card_wrap_combis_on_flop1 = self.wrap_draw_on_flop_generator[1]
        self.is_wrap_draw_on_flop2 = self.wrap_draw_on_flop_generator[2]
        self.three_card_wrap_combis_on_flop2 = self.wrap_draw_on_flop_generator[3]

        # Is there a straight draw on either flops
        # N.B. Accounts for if straight completed on flop, it will contains only higher straights possible!
        self.two_card_straight_draw_combi_flop_gen = self.two_card_straight_draw_combi_flop()
        self.two_card_straight_draw_combi_flop1 = self.two_card_straight_draw_combi_flop_gen[0]
        self.two_card_straight_draw_combi_flop2 = self.two_card_straight_draw_combi_flop_gen[1]

        # Is straight flush possible, or rather all two card straight flush combis
        # e.g. [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        self.two_card_straight_flush_on_flop_combis = self.two_card_straight_flush_combis_on_flop_generator()

        # Is the flop a rainbow_board
        self.is_flop_rainbow_generator = self.is_flop_rainbow()
        self.is_flop1_rainbow = self.is_flop_rainbow_generator[0]
        self.is_flop2_rainbow = self.is_flop_rainbow_generator[1]

        # Is dry_board; that is no flush draw or straight draw on the flop
        self.dry_flop_generator = self.dry_flop()
        self.dry_flop1 = self.dry_flop_generator[0]
        self.dry_flop2 = self.dry_flop_generator[1]

        # flopped top pair on dry flop
        self.flopped_top_pair_on_dry_flop1 = True if self.dry_flop1 and self.flop1_nums[0] in self.num_list else False
        self.flopped_top_pair_on_dry_flop2 = True if self.dry_flop2 and self.flop2_nums[0] in self.num_list else False

        # DO NOT MOVE THIS LOWER DOWN
        # Nullif helper - I use the below when nullifying things!
        self.nullify_straight_flush_board_pair_generator = self.nullify_straight_flush_board_pair()
        self.flop1_straight_flush_board_paired_nullified = self.nullify_straight_flush_board_pair_generator[0]
        self.flop2_straight_flush_board_paired_nullified = self.nullify_straight_flush_board_pair_generator[1]
        self.flop1_flush_board_pair_nullified_only = self.nullify_straight_flush_board_pair_generator[2]
        self.flop2_flush_board_pair_nullified_only = self.nullify_straight_flush_board_pair_generator[3]

        # one-toned flop check; either flush draw or straight draw on flop but not both
        # Don't change the order of the below I used two-toned in one-toned
        self.flop_two_toned_generator = self.two_toned_check()
        self.flop1_two_toned = self.flop_two_toned_generator[0]
        self.flop2_two_toned = self.flop_two_toned_generator[1]
        self.one_toned_flop_generator = self.one_toned_flop()
        self.flop1_one_toned = self.one_toned_flop_generator[0]
        self.flop2_one_toned = self.one_toned_flop_generator[1]

        # Inspiration: old_bot_run6_2_scenario6; 4 gapper at least between all the flop nums
        self.flop_four_gapper_between_all_nums_flop_gen = self.flop_four_gapper_between_all_nums_flop()
        self.flop_four_gapper_between_all_nums_flop1 = self.flop_four_gapper_between_all_nums_flop_gen[0]
        self.flop_four_gapper_between_all_nums_flop2 = self.flop_four_gapper_between_all_nums_flop_gen[1]

        # new_bot_run14_scenario13; but came across it a few times before
        # e.g. J 6 3 rainbow; where two gapper between bottom two cards; it is rated one_toned but it is 'weaker' one toned?
        # TODO: ADD IT LATER, maybe no need
        #   Deifnitely worht adding, see latest bot run where my hand is Q Q 9 9 6 4 will be new_bot_run15

        # Inspiration from bot_run110_scenario1
        # If one-toned straight, check if the two straight draw cards are between first or second two
        # If second two and I have two pair with top pair or just top pair, my hand is stronger than if straight draw was with first two cards
        self.flop_one_toned_lower_cards_straight_draw_gen = self.flop_one_toned_lower_cards_straight_draw()
        self.flop1_one_toned_lower_cards_straight_draw = self.flop_one_toned_lower_cards_straight_draw_gen[0]
        self.flop2_one_toned_lower_cards_straight_draw = self.flop_one_toned_lower_cards_straight_draw_gen[1]

        # A closed straight is completed where all nums are low (not necessarily I have it)
        self.low_closed_straight_on_flop_gen = self.low_closed_straight_on_flop()
        self.low_closed_straight_on_flop1 = self.low_closed_straight_on_flop_gen[0]
        self.low_closed_straight_on_flop2 = self.low_closed_straight_on_flop_gen[1]


    def nullify_straight_flush_board_pair(self):
        flop1_straight_flush_bp_nullified = True if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1 or self.is_straight_completed_on_flop1 else False
        flop2_straight_flush_bp_nullified = True if self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2 or self.is_straight_completed_on_flop2 else False
        flop1_flush_bp_nullified_only = True if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1 else False
        flop2_flush_bp_nullified_only = True if self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2 else False
        return flop1_straight_flush_bp_nullified, flop2_straight_flush_bp_nullified, flop1_flush_bp_nullified_only, flop2_flush_bp_nullified_only

    def is_any_board_paired_on_flop(self):
        """
        This function will return:
         1) if the given flop is paired,
         2) if it is an 'low' paired or 'high' paired.  'low' paired 10 3 3 board, and 'high' paired 10 10 3 board
        """
        # self.flop1 = [[14, 'S'], [6, 'S'], [5, 'C']]
        is_flop1_paired = True if len(set(self.flop1_nums)) < 3 else False
        is_flop2_paired = True if len(set(self.flop2_nums)) < 3 else False

        if is_flop1_paired:
            high_or_low_paired_board_flop1 = 'high' if self.flop1_nums[0] == self.flop1_nums[1] else 'low'
            paired_card_flop1 = self.flop1_nums[0] if high_or_low_paired_board_flop1 == 'high' else self.flop1_nums[2]
        else:
            high_or_low_paired_board_flop1 = None
            paired_card_flop1 = None
        if is_flop2_paired:
            high_or_low_paired_board_flop2 = 'high' if self.flop2_nums[0] == self.flop2_nums[1] else 'low'
            paired_card_flop2 = self.flop2_nums[0] if high_or_low_paired_board_flop2 == 'high' else self.flop2_nums[2]
        else:
            high_or_low_paired_board_flop2 = None
            paired_card_flop2 = None

        return (is_flop1_paired, high_or_low_paired_board_flop1, paired_card_flop1, is_flop2_paired,
                high_or_low_paired_board_flop2, paired_card_flop2)

    def is_board_paired_with_all_nums_ten_or_higher_flop(self):
        is_board_paired_with_all_nums_ten_or_higher_flop1 = True if self.is_board_paired_on_flop1 and all(num >= 10 for num in self.flop1_nums) else False
        is_board_paired_with_all_nums_ten_or_higher_flop2 = True if self.is_board_paired_on_flop2 and all(num >= 10 for num in self.flop2_nums) else False
        return is_board_paired_with_all_nums_ten_or_higher_flop1, is_board_paired_with_all_nums_ten_or_higher_flop2

    def board_paired_on_flop_with_paired_card_on_other_flop(self):
        """Returns true if a board is paired on the flop and one of the paired cards is on the other flop"""
        board_paired_on_flop1_with_paired_card_on_other_flop = True if (self.high_or_low_paired_board_flop1 == 'high' and self.flop1_nums[0] in self.flop2_nums) or (self.high_or_low_paired_board_flop1 == 'low' and self.flop1_nums[1] in self.flop2_nums) else False
        board_paired_on_flop2_with_paired_card_on_other_flop = True if (self.high_or_low_paired_board_flop2 == 'high' and self.flop2_nums[0] in self.flop1_nums) or (self.high_or_low_paired_board_flop2 == 'low' and self.flop2_nums[1] in self.flop1_nums) else False
        return board_paired_on_flop1_with_paired_card_on_other_flop, board_paired_on_flop2_with_paired_card_on_other_flop

    def made_flush_on_flop(self):
        """
        This function will return:
        1) if there is a flush made on either flops
        2) the nut flush nums
        3) the nut flush suit

        (R)!!! - note that the nut flush nums is NOT the highest num on the board that has that suit.
        It is the highest number that is NOT on the flop.
        For example, [14, 13, 12] and they are all 'hearts' or whatever suit, then the nut flush nums is 11.

        Note also that I realised later on, I NEED TO CHECK THE OTHER BOARD TO SEE IF THE NUT FLUSH CARD IS THERE!
        IF IT IS THEN WHAT I THINK IS THE NUT FLUSH NUMS IS NOT.
        """
        flop1_suit = [card[1] for card in self.flop1]
        flop2_suit = [card[1] for card in self.flop2]

        is_flush_completed_flop1 = True if len(set(flop1_suit)) == 1 else False
        is_flush_completed_flop2 = True if len(set(flop2_suit)) == 1 else False
        nut_flush_nums_flop1 = None
        nut_flush_nums_flop2 = None
        nut_flush_suit_flop1 = None
        nut_flush_suit_flop2 = None

        if is_flush_completed_flop1:
            nut_flush_suit_flop1 = flop1_suit[0]
            potential_nut_flush_nums_flop1 = 14
            while potential_nut_flush_nums_flop1 > 2:
                if [potential_nut_flush_nums_flop1, nut_flush_suit_flop1] not in self.flop1 \
                        and [potential_nut_flush_nums_flop1, nut_flush_suit_flop1] not in self.flop2:
                    nut_flush_nums_flop1 = potential_nut_flush_nums_flop1
                    break
                else:
                    potential_nut_flush_nums_flop1 -= 1

        if is_flush_completed_flop2:
            nut_flush_suit_flop2 = flop2_suit[0]
            potential_nut_flush_nums_flop2 = 14
            while potential_nut_flush_nums_flop2 > 2:
                if [potential_nut_flush_nums_flop2, nut_flush_suit_flop2] not in self.flop1 \
                        and [potential_nut_flush_nums_flop2, nut_flush_suit_flop2] not in self.flop2:
                    nut_flush_nums_flop2 = potential_nut_flush_nums_flop2
                    break
                else:
                    potential_nut_flush_nums_flop2 -= 1

        # N.B No need to nullify, if there is a flush on board it is impossible for the board to be paired!
        return is_flush_completed_flop1, is_flush_completed_flop2, nut_flush_nums_flop1,\
               nut_flush_suit_flop1, nut_flush_nums_flop2, nut_flush_suit_flop2

    def made_second_nut_flush_on_flop(self):
        """To work out second nut flush nums, start with nut flush nums
        take one away from it, and check it is not on the flop;
        if it is then tak another one away from it, and keep doing this
        until it is not on the flop."""
        second_nut_flush_nums_flop1, second_nut_flush_suit_flop1 = None, None
        second_nut_flush_nums_flop2, second_nut_flush_suit_flop2 = None, None

        if self.nut_flush_nums_flop1:
            potential_sec_nut_flush_nums_flop1 = self.nut_flush_nums_flop1 - 1
            while potential_sec_nut_flush_nums_flop1 >= 2:
                if [potential_sec_nut_flush_nums_flop1, self.nut_flush_suit_flop1] in self.flop1:
                    potential_sec_nut_flush_nums_flop1 -= 1
                else:
                    second_nut_flush_nums_flop1, second_nut_flush_suit_flop1 = potential_sec_nut_flush_nums_flop1, self.nut_flush_suit_flop1
                    break
        if self.nut_flush_nums_flop2:
            potential_sec_nut_flush_nums_flop2 = self.nut_flush_nums_flop2 - 1
            while potential_sec_nut_flush_nums_flop2 >= 2:
                if [potential_sec_nut_flush_nums_flop2, self.nut_flush_suit_flop2] in self.flop2:
                    potential_sec_nut_flush_nums_flop2 -= 1
                else:
                    second_nut_flush_nums_flop2, second_nut_flush_suit_flop2 = potential_sec_nut_flush_nums_flop2, self.nut_flush_suit_flop2
                    break

        return second_nut_flush_nums_flop1, second_nut_flush_suit_flop1, second_nut_flush_nums_flop2, second_nut_flush_suit_flop2

    def made_straight_on_flop(self):
        """
        This function returns 3 things:

        1) This function will determine if there is a straight on board - doesn't mean I have the straight.
        e.g. if the flops is 3,4,5 or 3,4,6 or 3,4,7 then this returns True.
        if flop is 2,4,8 then it returns False.

        2) It will also return all the two_card_combinations that complete the straight; not just the nut
        straight but any straight.
        It will store these two card straight making combis in order of nuttiness starting with the nut straight.

        3) It will also return 'O' or 'C' to indicate if the straight is Open or Closed;
        closed would be: 3,4,7 or 3,4,5, 3,5,7. And the open would be 3,6,7.
        - in coding terms as long both the straight completing cards are not lower than two of the three flop cards,
        then we have a closed straight, otherwise it is open.

        A closed straight will change much less often, whereas an open straight will change often, as there is
        a wrap potential going up, so you won't want to go too crazy unless you are nutted on other board.

        Edge case: I'll make another category for 2,4,5 for example, and called it open closed, i.e. 'OC'.
        Other examples are 4,6,7. The gap is between the first and second or second and third card.
        I am adding this as it helps with evaluation on the flop.

        CAVEAT to open/closed straight (from bot_run40 scenario4);
        N.B. In this scenario it is Q J 9 ; need to add CAVEAT to closed!
        If three cards are close to AKQJ10, I think the lowest closed is
        exactly 9 J Q; because there is no higher straight if someone has A K.

        But 8 10 J, if someone has Q K, there is a highest straight draw.

        CODEWISE, it is easiest way is to say that if on the flop there is a straight
        and 9 is the smallest num on the flop, then it is automatically a closed straight.
        """
        all_two_card_straight_completing_combi_on_flop1 = []
        all_two_card_straight_completing_combi_on_flop2 = []
        open_or_closed_straight_flop1 = None
        open_or_closed_straight_flop2 = None

        for j in range(2):
            all_two_card_straight_completing_combi_on_flop = []
            open_or_closed_straight = None
            if j == 0:
                flop_nums = self.flop1_nums

            if j == 1:
                flop_nums = self.flop2_nums

            # check if straight completed on flop
            total_distance_of_flop_cards = 0

            total_distance_of_flop_cards += flop_nums[0] - flop_nums[1]
            total_distance_of_flop_cards += flop_nums[1] - flop_nums[2]

            # Gather all two card combis that complete the straight, and determine if it's open or closed straight
            # case 1) one gap between each card, e.g. 9 7 5
            
            if flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] == 2:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[1]+1, flop_nums[2]+1])
                open_or_closed_straight = 'C'
            # case 2) no gaps between each card, e.g. 9 8 7
            if flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] == 1:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]+2, flop_nums[0]+1])  # 11 10
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]+1, flop_nums[2]-1])  # 10 6
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[2]-1, flop_nums[2]-2])  # 6 5
                open_or_closed_straight = 'C'
            # case 3) two gaps closed, e.g. 10 7 6
            if flop_nums[0] - flop_nums[1] == 3 and flop_nums[1] - flop_nums[2] == 1:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]-1, flop_nums[0]-2])  # 9 8
                open_or_closed_straight = 'C'
            # case 4) two gaps open, e.g. 10 9 6
            elif flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] == 3:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[1]-1, flop_nums[1]-2])  # 8 7
                open_or_closed_straight = 'O'
            # case 5) one total gap lower, e.g. 10 9 7
            elif flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] == 2:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]+1, flop_nums[1]-1])  # 11 8
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[1]-1, flop_nums[2]-1])  # 8 6
                open_or_closed_straight = 'C'
            # case 6) one total gap upper, e.g. 10 8 7
            elif flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] == 1:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]+1, flop_nums[0]-1])  # 11 9
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]-1, flop_nums[2]-1])  # 9 6
                open_or_closed_straight = 'C'

            # Consider if there's a straight with 14 (1) consideration, see comments
            if 14 in flop_nums:
                count_of_nums_less_than_five = 0
                flop_nums_set = set(flop_nums)
                for num in flop_nums_set:
                    if num <= 5:
                        count_of_nums_less_than_five += 1
                
                if count_of_nums_less_than_five == 2:
                    if flop_nums[0] == 14 and flop_nums[1] != flop_nums[2] and flop_nums[1] <= 5 and flop_nums[2] <= 5:
                        two_card_straight_making_combi = sorted([i for i in range(1,6) if i != 1 and i != flop_nums[1] and i !=flop_nums[2]], reverse=True)
                        all_two_card_straight_completing_combi_on_flop.append(two_card_straight_making_combi)
                        # Only 5 4 1 is a completed OPEN straight, others are all CLOSED.
                        open_or_closed_straight = 'O' if 5 in flop_nums and 4 in flop_nums else 'C'

            if j == 0:
                all_two_card_straight_completing_combi_on_flop1 = all_two_card_straight_completing_combi_on_flop
                open_or_closed_straight_flop1 = open_or_closed_straight
            elif j == 1:
                all_two_card_straight_completing_combi_on_flop2 = all_two_card_straight_completing_combi_on_flop
                open_or_closed_straight_flop2 = open_or_closed_straight

        is_straight_completed_on_flop1 = True if all_two_card_straight_completing_combi_on_flop1 else False
        is_straight_completed_on_flop2 = True if all_two_card_straight_completing_combi_on_flop2 else False

        # Remove any combis with nums higher than 14 or lower than 1, because I reference all_two_card_straight_completing_combi_on_flop[0]
        # to check if I have the nut straight for example
        temp1 = []
        temp2 = []
        for combi in all_two_card_straight_completing_combi_on_flop1:
            if all(1 <= card <= 14 for card in combi):
                temp1.append(combi)
        for combi in all_two_card_straight_completing_combi_on_flop2:
            if all(1 <= card <= 14 for card in combi):
                temp2.append(combi)
        all_two_card_straight_completing_combi_on_flop1 = temp1
        all_two_card_straight_completing_combi_on_flop2 = temp2

        # CAVEAT to open or closed; see function comments
        if is_straight_completed_on_flop1 and self.flop1_nums[0] >= 12:
            open_or_closed_straight_flop1 = 'C'
        if is_straight_completed_on_flop2 and self.flop2_nums[0] >= 12:
            open_or_closed_straight_flop2 = 'C'

        # Nullification, if flush on board (board can't be paired if straight is possible)
        if self.is_flush_completed_on_flop1:
            # all_two_card_straight_completing_combi_on_flop1 = []  using this in straight_flush so don't set it to []
            open_or_closed_straight_flop1 = None
        if self.is_flush_completed_on_flop2:
            # all_two_card_straight_completing_combi_on_flop2 = []
            open_or_closed_straight_flop2 = None

        return is_straight_completed_on_flop1, all_two_card_straight_completing_combi_on_flop1,\
               open_or_closed_straight_flop1, is_straight_completed_on_flop2,\
               all_two_card_straight_completing_combi_on_flop2, open_or_closed_straight_flop2

    def A2345_straight_completed_on_flop(self):
        """"Came across a scenario where 3 4 5 on flop.
        Doesn't feel like this is a A 2 3 4 5 straight completion.
        Let's say 'A' HAS TO BE ON THE FLOP. together with two other cards

        See bot_run7_recent scenario1"""
        A2345_straight_cards = [14, 2, 3, 4, 5]
        A2345_straight_completed_on_flop1 = True if all([num in A2345_straight_cards for num in self.flop1_nums]) and 14 in self.flop1_nums else False
        A2345_straight_completed_on_flop2 = True if all([num in A2345_straight_cards for num in self.flop2_nums]) and 14 in self.flop2_nums else False
        return A2345_straight_completed_on_flop1, A2345_straight_completed_on_flop2

    def nut_straight_num_shared(self):
        """Note that you only need to check it one way, i.e. checking if either or both nut straight nums in
        the two nut straight combis in flop1, if they are in flop2 is enough, no need to check the other way,
        as it is covered if you think about it; one cannot be true without the other being true."""
        one_num_shared_by_nut_straights = False
        num_that_is_in_both_nut_straights = None
        if self.two_card_combis_that_complete_the_straight_on_flop1 and self.two_card_combis_that_complete_the_straight_on_flop2:
            first_nut_straight_num_flop1 = self.two_card_combis_that_complete_the_straight_on_flop1[0][0]
            second_nut_straight_num_flop1 = self.two_card_combis_that_complete_the_straight_on_flop1[0][1]
            if first_nut_straight_num_flop1 in self.two_card_combis_that_complete_the_straight_on_flop2[0] and second_nut_straight_num_flop1 not in self.two_card_combis_that_complete_the_straight_on_flop2[0]:
                one_num_shared_by_nut_straights = True
                num_that_is_in_both_nut_straights = first_nut_straight_num_flop1
            if second_nut_straight_num_flop1 in self.two_card_combis_that_complete_the_straight_on_flop2[0] and first_nut_straight_num_flop1 not in self.two_card_combis_that_complete_the_straight_on_flop2[0]:
                one_num_shared_by_nut_straights = True
                num_that_is_in_both_nut_straights = second_nut_straight_num_flop1
        return one_num_shared_by_nut_straights, num_that_is_in_both_nut_straights


    # DRAWS
    def flush_draw_on_flop(self):
        """
        This function will return:
        1) if there is a flush draw on the flop
        2) the highest num of the flush draw
        3) suit of the flush.

        At this point we should have checked that flush has not completed on flop, so we can ignore that
        while considering different cases of flush draws and the highest flush nums card.

         # self.flop1 = [[14, 'S'], [6, 'S'], [5, 'C']]

         I forgot to consider the other board - like if the nut flush nums is on the other board.
         I've considered this in the below now.
         Note that I am nullifying (board paired and flush completed) not in the normal way but throughout the code.
        """
        flop1_suit = [card[1] for card in self.flop1]
        flop2_suit = [card[1] for card in self.flop2]

        is_flush_draw_flop1 = True if (len(set(flop1_suit)) == 2 and not self.is_board_paired_on_flop1) else False
        is_flush_draw_flop2 = True if (len(set(flop2_suit)) == 2 and not self.is_board_paired_on_flop2) else False
        nut_flush_draw_nums_flop1 = None
        nut_flush_draw_nums_flop2 = None
        nut_flush_draw_suit_flop1 = None
        nut_flush_draw_suit_flop2 = None

        # By running this check directly below it is nullifying
        # NOTE TO SELF! - not nullifying here, because I want to detect flush draw on board_paired sometimes
        if len(set(flop1_suit)) == 2:
            if flop1_suit[0] == flop1_suit[1]:  # compare first and second card suits
                nut_flush_draw_suit_flop1 = flop1_suit[0]
            else:
                nut_flush_draw_suit_flop1 = flop1_suit[2]

            # Look for the nut flush nums - check on other board, as it could be there
            potential_nut_flush_nums_flop1 = 14
            while potential_nut_flush_nums_flop1 > 2:
                if [potential_nut_flush_nums_flop1, nut_flush_draw_suit_flop1] not in self.flop1 and \
                   [potential_nut_flush_nums_flop1, nut_flush_draw_suit_flop1] not in self.flop2:
                    nut_flush_draw_nums_flop1 = potential_nut_flush_nums_flop1
                    break
                else:
                    potential_nut_flush_nums_flop1 -= 1

        if len(set(flop2_suit)) == 2:
            if flop2_suit[0] == flop2_suit[1]:  # compare first and second card suits
                nut_flush_draw_suit_flop2 = flop2_suit[0]
            else:
                nut_flush_draw_suit_flop2 = flop2_suit[2]
            potential_nut_flush_nums_flop2 = 14
            while potential_nut_flush_nums_flop2 > 2:
                if [potential_nut_flush_nums_flop2, nut_flush_draw_suit_flop2] not in self.flop1 and \
                   [potential_nut_flush_nums_flop2, nut_flush_draw_suit_flop2] not in self.flop2:
                    nut_flush_draw_nums_flop2 = potential_nut_flush_nums_flop2
                    break
                else:
                    potential_nut_flush_nums_flop2 -= 1
        return is_flush_draw_flop1, nut_flush_draw_nums_flop1, nut_flush_draw_suit_flop1,\
               is_flush_draw_flop2, nut_flush_draw_nums_flop2, nut_flush_draw_suit_flop2

    def second_and_third_nut_flush_draw(self):
        """
        Returns the second nut flush draw nums and suit.

        No computation needed, on the flop only one flush draw possible.
        So use the nut flush draw num and suit, and just do num -1, but with the check that num -1 isn't on either flops,
        otherwise second nut flush draw is num -2, etc.
        """
        second_nut_flush_draw_nums_flop1 = None
        second_nut_flush_draw_nums_flop2 = None
        third_nut_flush_draw_nums_flop1 = None
        third_nut_flush_draw_nums_flop2 = None
        flop1_flop2_combined = self.flop1 + self.flop2  # will just be a big list of [[num1, suit1], [num2, suit2], ...]

        if self.nut_flush_draw_nums_on_flop1:
            for num in reversed(range(self.nut_flush_draw_nums_on_flop1)):
                if [num, self.nut_flush_draw_suit_on_flop1] not in flop1_flop2_combined:
                    second_nut_flush_draw_nums_flop1 = num
                    break
        if self.nut_flush_draw_nums_on_flop2:
            for num in reversed(range(self.nut_flush_draw_nums_on_flop2)):
                if [num, self.nut_flush_draw_suit_on_flop2] not in flop1_flop2_combined:
                    second_nut_flush_draw_nums_flop2 = num
                    break
        if second_nut_flush_draw_nums_flop1:
            for num in reversed(range(second_nut_flush_draw_nums_flop1)):
                if [num, self.nut_flush_draw_suit_on_flop1] not in flop1_flop2_combined:
                    third_nut_flush_draw_nums_flop1 = num
                    break
        if second_nut_flush_draw_nums_flop2:
            for num in reversed(range(second_nut_flush_draw_nums_flop2)):
                if [num, self.nut_flush_draw_suit_on_flop2] not in flop1_flop2_combined:
                    third_nut_flush_draw_nums_flop2 = num
                    break
        if self.is_board_paired_on_flop1:
            second_nut_flush_draw_nums_flop1 = False
            third_nut_flush_draw_nums_flop1 = False
        if self.is_board_paired_on_flop2:
            second_nut_flush_draw_nums_flop2 = False
            third_nut_flush_draw_nums_flop2 = False

        return second_nut_flush_draw_nums_flop1, second_nut_flush_draw_nums_flop2, third_nut_flush_draw_nums_flop1, third_nut_flush_draw_nums_flop2

    def wrap_draw_on_flop(self,):
        """
        This function will return
        1) True if there is a wrap draw on the flop.
        2) if the wrap is closed
        3) a list of all the three_card_wrap_combis_on_flop.
        For example, flop_nums= 12 6 5 then this returns [9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2].

        If straight completed, need to nullify a bit, but not completely;
        possible wraps;
        8 7 - then third card must be 6 5 or 4 only for straight to be completed.
        8 6 - third card must be 5 or 4
        8 5
        8 4 - straight can't be completed, so nw

        If below conditions met then we won't nullify completely if ***straight completed***;
        For all of them you need the above to be the first two cards of the flop
        Then, in first case;
            - if third card is 6, keep nut wrap only (11 10 9)
            - if third card is 5, keep top two wraps (11 10 9) and (10 9 6)
            - if third card is 4, keep top three wraps (11 10 9) and (10 9 6) and (9 6 5)
            N.B. The last wrap of the second and third case complete the straight, but you have higher wrap redraw.
        Then, in second case;
            - if third card is a 5, keep nut wrap (10 9 7)
            - if third card is a 4, keep top two wraps (10 9 7) and (9 7 5)
        Then, in last case;
            - third card can only be a 4 for straight to complete, so only keep top nut wrap (9 7 6)
        N.B. In the above combis I have the straight in many of the cases with the higher straight re-draw.

        N.B. Add the wraps that complete the straight too, it helps out massively with other functions
        where you have nut straight with wrap re-draw!
        """

        both_flop_nums = [self.flop1_nums, self.flop2_nums]
        three_card_wrap_combis_on_flop = []
        three_card_wrap_combis_on_flop1 = []
        three_card_wrap_combis_on_flop2 = []
        for flop_nums in both_flop_nums:
            for indx in range(len(flop_nums) - 1):
                if flop_nums[indx] - flop_nums[indx+1] == 1:  # 8 7
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 3, flop_nums[indx] + 2, flop_nums[indx] + 1])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 2, flop_nums[indx] + 1, flop_nums[indx+1] - 1])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 1, flop_nums[indx+1] - 1, flop_nums[indx+1] - 2])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx+1] - 1, flop_nums[indx+1] - 2, flop_nums[indx+1] - 3])
                if flop_nums[indx] - flop_nums[indx+1] == 2:  # 8 6
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 2, flop_nums[indx] + 1, flop_nums[indx] - 1])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 1, flop_nums[indx] - 1, flop_nums[indx+1] - 1])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] - 1, flop_nums[1] - 1, flop_nums[indx+1] - 2])
                if flop_nums[indx] - flop_nums[indx+1] == 3:  # 8 5
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] + 1, flop_nums[indx] - 1, flop_nums[indx] - 2])
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] - 1, flop_nums[indx] - 2, flop_nums[indx+1] - 1])
                if flop_nums[indx] - flop_nums[indx+1] == 4:  # 8 4
                    three_card_wrap_combis_on_flop.append([flop_nums[indx] - 1, flop_nums[indx] - 2, flop_nums[indx] - 3])
            if flop_nums == self.flop1_nums:
                # See shallow copy as to why we need [:] at the end, otherwise we are assgning three_card_wrap_combis_on_flop1 to three_card_wrap_combis_on_flop
                # so when we change the latter later on, the former changes too!!!
                three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop[:]
                three_card_wrap_combis_on_flop = []
            else:
                three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop[:]
                three_card_wrap_combis_on_flop = []
        
        # Nullify SOME draws if straight completed
        if self.is_straight_completed_on_flop1 and three_card_wrap_combis_on_flop1:
            if self.flop1_nums[0] - self.flop1_nums[1] == 1:  # 8 7
                if self.flop1_nums[1] - self.flop1_nums[2] == 1:  # 6
                    three_card_wrap_combis_on_flop1 = [three_card_wrap_combis_on_flop1[0]]  # Needs to be a list of list.
                elif self.flop1_nums[1] - self.flop1_nums[2] == 2:  # 5
                    three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop1[:2]
                elif self.flop1_nums[1] - self.flop1_nums[2] == 3:  # 4
                    three_card_wrap_combis_on_flop1 = three_card_wrap_combis_on_flop1[:3]
                else:
                    three_card_wrap_combis_on_flop1 = []
        if self.is_straight_completed_on_flop2 and three_card_wrap_combis_on_flop2:
            if self.flop2_nums[0] - self.flop2_nums[1] == 1:  # 8 7
                if self.flop2_nums[1] - self.flop2_nums[2] == 1:  # 6
                    three_card_wrap_combis_on_flop2 = [three_card_wrap_combis_on_flop2[0]]
                elif self.flop2_nums[1] - self.flop2_nums[2] == 2:  # 5
                    three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop2[:2]
                elif self.flop2_nums[1] - self.flop2_nums[2] == 3:  # 4
                    three_card_wrap_combis_on_flop2 = three_card_wrap_combis_on_flop2[:3]
                else:
                    three_card_wrap_combis_on_flop2 = []

        # Remove any numbers higher than 14;
        # I reference three_card_wrap_combi[0] in other functions
        final_three_card_wrap_combis_on_flop1 = []
        for combi in three_card_wrap_combis_on_flop1:
            if all(num <= 14 for num in combi):
                final_three_card_wrap_combis_on_flop1.append(combi)
        final_three_card_wrap_combis_on_flop2 = []
        for combi in three_card_wrap_combis_on_flop2:
            if all(num <= 14 for num in combi):
                final_three_card_wrap_combis_on_flop2.append(combi)

        # If A on flop and any other 2 3 4 5 on flop, then there is a wrap, so add it
        if not self.is_straight_completed_on_flop1:
            if 14 in self.flop1_nums and any(num in self.flop1_nums for num in [2, 3, 4, 5]):
                final_three_card_wrap_combis_on_flop1.append([num for num in [2, 3, 4, 5] if num not in self.flop1_nums])
        if not self.is_straight_completed_on_flop2:
            if 14 in self.flop2_nums and any(num in self.flop2_nums for num in [2, 3, 4, 5]):
                final_three_card_wrap_combis_on_flop2.append([num for num in [2, 3, 4, 5] if num not in self.flop2_nums])

        # Nullify if board paired or flush completed
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            final_three_card_wrap_combis_on_flop1 = []
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            final_three_card_wrap_combis_on_flop2 = []

        wrap_draw_flop1 = True if final_three_card_wrap_combis_on_flop1 else False
        wrap_draw_flop2 = True if final_three_card_wrap_combis_on_flop2 else False
        return wrap_draw_flop1, final_three_card_wrap_combis_on_flop1, wrap_draw_flop2, final_three_card_wrap_combis_on_flop2

    def two_card_straight_draw_combi_flop(self):
        """
        This function will simply return a list of all the two card straight draw combis.
        
        I used this list in a few places to determine if I have a straight draw.
        So nullify/empty the list if board paired or flush complete.

        Straight complete is a special case, where if I have higher straight draw I will still consider it.

        All possible scenarios of straight draws; ••if straight complete•• but I have higher straight draw.
        8 7  (only keep 10 9 and 9 6 for higher straight draw)
        8 6  (only keep 9 7 for the higher straight draw)
        8 5  (empty the list, there is no higher straight draw if straight is completed)

        ## If straight completed on flop, do not nullify completely:
        The at most a difference of 3 allows for straight draw to be possible.
        It can be tricky, so let's say that we won't nullify if there is a straight made.
        And if the straight draw making cards are the first two cards; i.e. the 8 7 or 8 6 above
        are the first two cards on the flop, and I have either the nut or second nut straight draw.
        If these conditions met, then do not nullify; or rather KEEP THE TOP TWO STRAIGHT DRAWS ONLY.
        """
        two_card_flop1_straight_draw_combis = []
        two_card_flop2_straight_draw_combis = []
        two_card_flop_straight_draw_combis = []
        for flop in [self.flop1_nums, self.flop2_nums]:
            for indx in range(len(flop) - 1):
                if flop[indx] - flop[indx+1] == 1:  # 8 7
                    two_card_flop_straight_draw_combis.append([flop[indx]+2, flop[indx] + 1])
                    two_card_flop_straight_draw_combis.append([flop[indx] + 1, flop[indx+1] - 1])
                    two_card_flop_straight_draw_combis.append([flop[indx+1] - 1, flop[indx+1] - 2])
                if flop[indx] - flop[indx+1] == 2:  # 8 6
                    two_card_flop_straight_draw_combis.append([flop[indx] + 1, flop[indx] - 1])
                    two_card_flop_straight_draw_combis.append([flop[indx] - 1, flop[indx+1] - 1])
                if flop[indx] - flop[indx+1] == 3:  # 8 5
                    two_card_flop_straight_draw_combis.append([flop[indx] - 1, flop[indx] - 2])
            if flop == self.flop1_nums:
                # See shallow copy as to why we need [:] at the end, otherwise we are assigning three_card_wrap_combis_on_flop1 to three_card_wrap_combis_on_flop
                # so when we change the latter later on, the former changes too!!!
                two_card_flop1_straight_draw_combis = two_card_flop_straight_draw_combis[:]
                two_card_flop_straight_draw_combis = []
            else:
                two_card_flop2_straight_draw_combis = two_card_flop_straight_draw_combis[:]

        # Nullify-ish if straight completed
        if self.is_straight_completed_on_flop1:
            if self.flop1_nums[0] - self.flop1_nums[1] == 2:  # 8 6 (then third card must be a 5 or 4)
                if len(two_card_flop1_straight_draw_combis) >= 1:
                    two_card_flop1_straight_draw_combis = [two_card_flop1_straight_draw_combis[0]]
            elif self.flop1_nums[0] - self.flop1_nums[1] == 1:  # 8 7
                if len(two_card_flop1_straight_draw_combis) >= 2:
                    two_card_flop1_straight_draw_combis = two_card_flop1_straight_draw_combis[:2]
            else:
                two_card_flop1_straight_draw_combis = []

        if self.is_straight_completed_on_flop2:
            if self.flop2_nums[0] - self.flop2_nums[1] == 2:
                if len(two_card_flop2_straight_draw_combis) >= 1:
                    two_card_flop2_straight_draw_combis = [two_card_flop2_straight_draw_combis[0]]
            elif self.flop2_nums[0] - self.flop2_nums[1] == 1:
                if len(two_card_flop2_straight_draw_combis) >= 2:
                    two_card_flop2_straight_draw_combis = two_card_flop2_straight_draw_combis[:2]
            else:
                two_card_flop2_straight_draw_combis = []

        # Remove any numbers higher than 14;
        # I'm not sure but I think I reference two_card_flop1_straight_draw_combis[0] in some places
        final_two_card_flop1_straight_draw_combis = []
        for combi in two_card_flop1_straight_draw_combis:
            if all(num <= 14 for num in combi):
                final_two_card_flop1_straight_draw_combis.append(combi)
        final_two_card_flop2_straight_draw_combis = []
        for combi in two_card_flop2_straight_draw_combis:
            if all(num <= 14 for num in combi):
                final_two_card_flop2_straight_draw_combis.append(combi)

        # Nullify completely if flush completed or board paired
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            two_card_flop1_straight_draw_combis = []
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            two_card_flop2_straight_draw_combis = []

        return two_card_flop1_straight_draw_combis, two_card_flop2_straight_draw_combis

    def is_flop_rainbow(self):
        flop1_suit = [card[1] for card in self.flop1]
        flop2_suit = [card[1] for card in self.flop2]
        is_flop1_rainbow = True if len(set(flop1_suit)) == 3 else False
        is_flop2_rainbow = True if len(set(flop2_suit)) == 3 else False
        return is_flop1_rainbow, is_flop2_rainbow

    def two_card_straight_flush_combis_on_flop_generator(self):
        """ Returns True if there is a straight flush **possible** on the given flop.
        For straight flush to be possible flush needs to be completed, and straight needs to be completed.
        (R)!!!! ONE THING TO NOTE IS THAT IN THIS CASE I CAN RETURN ALL STRAIGHT FLUSH COMBIS ON EITHER
        BOARDS ALL IN ONE - DON'Y NEED TO SPLIT UP INTO FLOP1 AND FLOP2 !!! - THINK ABOUT IT ;) """
        two_card_straight_flush_combis = []

        if self.is_flush_completed_on_flop1 and self.two_card_combis_that_complete_the_straight_on_flop1:
            # check for each straight completing combi if the suits are the flush completing kind, if so we have a straight flush!
            for combi in self.two_card_combis_that_complete_the_straight_on_flop1:
                num_suit_combi1 = [combi[0], self.nut_flush_suit_flop1]
                num_suit_combi2 = [combi[1], self.nut_flush_suit_flop1]
                two_card_straight_flush_combis.append([num_suit_combi1, num_suit_combi2])

        if self.is_flush_completed_on_flop2 and self.two_card_combis_that_complete_the_straight_on_flop2:
            # check for each straight completing combi if the suits are the flush completing kind, if so we have a straight flush!
            for combi in self.two_card_combis_that_complete_the_straight_on_flop2:
                num_suit_combi1 = [combi[0], self.nut_flush_suit_flop2]
                num_suit_combi2 = [combi[1], self.nut_flush_suit_flop2]
                two_card_straight_flush_combis.append([num_suit_combi1, num_suit_combi2])

        return two_card_straight_flush_combis

    def dry_flop(self):
        """
        Will return True if either flops is dry.
        A dry flop is considered one where there is no flush or straight draw.
        """
        flop1_is_dry = True if not self.two_card_straight_draw_combi_flop1 and not self.is_flush_draw_on_flop1 and not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 else False
        flop2_is_dry = True if not self.two_card_straight_draw_combi_flop2 and not self.is_flush_draw_on_flop2 and not self.is_board_paired_on_flop2 and not self.is_flush_completed_on_flop2 else False
        return flop1_is_dry, flop2_is_dry

    def one_toned_flop(self):
        """
        A flop is one-toned if only there is a flush or straight draw but not both.
        Or if flop is dry. Technically not one-toned but the way I use one-toned it is fine, and
        in fact good to include dry flop.
        """
        # N.B. I reference two_toned here because I want to account for the fact that if the straight draw has more than two gaps
        # I won't count that as a tone- and that is calculated in two-toned!
        flop1_one_toned = True if (self.is_flush_draw_on_flop1 or self.two_card_straight_draw_combi_flop1) and (not self.flop1_two_toned or self.dry_flop1) else False
        flop2_one_toned = True if (self.is_flush_draw_on_flop2 or self.two_card_straight_draw_combi_flop2) and (not self.flop2_two_toned or self.dry_flop2) else False

        # inspo; snips2_scenario5 on turn; if two of the cards are <= 5, then I think worth making it one-toned
        if self.is_flush_draw_on_flop1:
            if self.flop1_nums[0] - self.flop1_nums[1] >= 4 and self.flop1_nums[1] <= 5 and self.flop1_nums[2] <= 5:
                flop1_one_toned = True
        if self.is_flush_draw_on_flop2:
            if self.flop2_nums[0] - self.flop2_nums[1] >= 4 and self.flop2_nums[1] <= 5 and self.flop2_nums[2] <= 5:
                flop2_one_toned = True

        # Nullify
        flop1_one_toned = False if self.flop1_straight_flush_board_paired_nullified else flop1_one_toned
        flop2_one_toned = False if self.flop2_straight_flush_board_paired_nullified else flop2_one_toned
        return flop1_one_toned, flop2_one_toned

    def flop_one_toned_lower_cards_straight_draw(self):
        # check no flush draw and flop is one toned and second two cards are closer than first two cards
        flop1_one_toned_straight_lower_cards_paired = True if (len(set(self.flop1_suit)) == 3 and self.flop1_one_toned and 
                                                               self.flop1_nums[0] - self.flop1_nums[1] > self.flop1_nums[1] - self.flop1_nums[2]) else False
        flop2_one_toned_straight_lower_cards_paired = True if (len(set(self.flop2_suit)) == 3 and self.flop2_one_toned and
                                                               self.flop2_nums[0] - self.flop2_nums[1] > self.flop2_nums[1] - self.flop2_nums[2]) else False
        
        return flop1_one_toned_straight_lower_cards_paired, flop2_one_toned_straight_lower_cards_paired


    def low_closed_straight_on_flop(self):
        low_closed_straight_on_flop1 = False
        low_closed_straight_on_flop2 = False

        if self.is_straight_completed_on_flop1 and self.open_or_closed_straight_flop1 == 'C' and self.flop1_nums[0] <= 7:
            low_closed_straight_on_flop1 = True
        if self.is_straight_completed_on_flop2 and self.open_or_closed_straight_flop2 == 'C' and self.flop2_nums[0] <= 7:
            low_closed_straight_on_flop2 = True
        # Nullify
        low_closed_straight_on_flop1 = False if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1 else low_closed_straight_on_flop1
        low_closed_straight_on_flop2 = False if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2 else low_closed_straight_on_flop2
        return low_closed_straight_on_flop1, low_closed_straight_on_flop2

    def flopped_top_pair_with_three_overs_to_two_low_nums(self):
        """ e.g. J 3 4 and I have A Q J 10 7 5
        Say two nums below a 7 and one above 10"""
        flopped_top_pair_with_three_overs_to_two_low_nums_flop1 = False
        flopped_top_pair_with_three_overs_to_two_low_nums_flop2 = False
        if (self.flop1_nums[0] > 10 and self.flop1_nums[0] in self.num_list and self.flop1_nums[1] < 7 and
                sum(num for num in self.num_list if num - self.flop1_nums[1] >= 5) >= 4):
            flopped_top_pair_with_three_overs_to_two_low_nums_flop1 = True
        if (self.flop2_nums[0] > 10 and self.flop2_nums[0] in self.num_list and self.flop2_nums[1] < 7 and
            sum(num for num in self.num_list if num - self.flop2_nums[1] >= 5) >= 4):
            flopped_top_pair_with_three_overs_to_two_low_nums_flop2 = True
        return flopped_top_pair_with_three_overs_to_two_low_nums_flop1, flopped_top_pair_with_three_overs_to_two_low_nums_flop2

    def two_toned_check(self):
        """Returns True if flop has both a flush and straight draw on board.
        N.B. IMPORTANTLY:
        For the straight part of two-toned I will only consider if the two cards have at
        most one gap between them. If they have two gaps, it won't count."""
        flop1_nums_max_one_gapper = True if (self.flop1_nums[0] - self.flop1_nums[1] in (1, 2)) or (self.flop1_nums[1] - self.flop1_nums[2] in (1, 2)) else False
        flop2_nums_max_one_gapper = True if (self.flop2_nums[0] - self.flop2_nums[1] in (1, 2)) or (self.flop2_nums[1] - self.flop2_nums[2] in (1, 2)) else False
        flop1_two_toned = True if self.nut_flush_draw_nums_on_flop1 and flop1_nums_max_one_gapper else False
        flop2_two_toned = True if self.nut_flush_draw_nums_on_flop2 and flop2_nums_max_one_gapper else False
        # Nullify
        flop1_two_toned = False if self.flop1_straight_flush_board_paired_nullified else flop1_two_toned
        flop2_two_toned = False if self.flop2_straight_flush_board_paired_nullified else flop2_two_toned
        return flop1_two_toned, flop2_two_toned

    def flop_four_gapper_between_all_nums_flop(self):
        """There is a gap of 4 between first two and second two nums on the flop
        e.g. K 6 2"""
        flop_four_gapper_between_all_nums_flop1 = True if (self.flop1_nums[0] - self.flop1_nums[1] >=4) and (self.flop1_nums[1] - self.flop1_nums[2] >=4) else False
        flop_four_gapper_between_all_nums_flop2 = True if (self.flop2_nums[0] - self.flop2_nums[1] >=4) and (self.flop2_nums[1] - self.flop2_nums[2] >=4) else False
        return flop_four_gapper_between_all_nums_flop1, flop_four_gapper_between_all_nums_flop2


class FillHandOnFlop(FlopHelper):

    def __init__(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        # As a learning point, the order of the below matters; if you use an attribute in a function before
        # the attribute was initialised, you will of course get an error.
        FlopHelper.__init__(self, num_list, suit_list, flop1, flop2)
        self.num_list = num_list
        self.suit_list = suit_list
        self.my_position = my_position
        self.flop1 = flop1
        self.flop2 = flop2
        self.flop1_nums = [card[0] for card in self.flop1]
        self.flop2_nums = [card[0] for card in self.flop2]
        self.flop1_suits = [card[1] for card in self.flop1]
        self.flop2_suits = [card[1] for card in self.flop2]

        # Nothing completed helper function
        self.nothing_completed_flop1 = True if not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1 else False
        self.nothing_completed_flop2 = True if not self.is_board_paired_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_straight_completed_on_flop2 else False

        # Paired nums in my hand
        self.list_of_nums_pairs_in_my_hand = self.paired_nums_in_my_hand()

        # HELPERS - Grouping things in flushes/straights/draws will have issues that
        # something referenced before assignment, so these helpers are to help with that

        # Flopped Flush draws helper
        self.flopped_nut_flush_draw_generator = self.flopped_nut_flush_draw()
        self.flopped_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[0]
        self.flopped_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[1]

        # Flopped Nut wrap helper
        self.flopped_nut_wrap_on_flop_generator = self.flopped_nut_wrap_on_flop()
        self.flopped_nut_wrap_on_rainbow_flop1 = self.flopped_nut_wrap_on_flop_generator[0]
        self.flopped_nut_wrap_on_rainbow_flop2 = self.flopped_nut_wrap_on_flop_generator[1]
        self.flopped_nut_wrap_on_any_flop1 = self.flopped_nut_wrap_on_flop_generator[2]
        self.flopped_nut_wrap_on_any_flop2 = self.flopped_nut_wrap_on_flop_generator[3]
        self.flopped_any_wrap_on_rainbow_flop1 = self.flopped_nut_wrap_on_flop_generator[4]
        self.flopped_any_wrap_on_rainbow_flop2 = self.flopped_nut_wrap_on_flop_generator[5]

        # Flopped second nut wrap on any flop
        self.flopped_second_nut_wrap_on_any_flop_generator = self.flopped_second_nut_wrap_on_any_flop()
        self.flopped_second_nut_wrap_flop1 = self.flopped_second_nut_wrap_on_any_flop_generator[0]
        self.flopped_second_nut_wrap_flop2 = self.flopped_second_nut_wrap_on_any_flop_generator[1]

        # Flopped second nut wrap that makes nut wrap with third flop num
        # Inspired by new_bot_run5_scenario6
        self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop_num_gen = self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop_num()
        self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop1 = self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop_num_gen[0]
        self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop2 = self.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop_num_gen[1]

        # Two pair helper
        self.flopped_any_two_pair_generator = self.flopped_any_two_pair()
        self.flopped_any_two_pair_flop1 = self.flopped_any_two_pair_generator[0]
        self.flopped_any_two_pair_flop2 = self.flopped_any_two_pair_generator[1]

        self.top_two_pair_generator = self.top_two_pair()
        self.flopped_top_two_pair_flop1 = self.top_two_pair_generator[0]
        self.flopped_top_two_pair_flop2 = self.top_two_pair_generator[1]
        self.flopped_two_pair_with_top_pair_gen = self.flopped_two_pair_with_top_pair()
        self.flopped_two_pair_with_top_pair_flop1 = self.flopped_two_pair_with_top_pair_gen[0]
        self.flopped_two_pair_with_top_pair_flop2 = self.flopped_two_pair_with_top_pair_gen[1]

        # top two pair on straight completed board
        self.flopped_top_two_pair_on_straight_completed_flop_gen = self.flopped_top_two_pair_on_straight_completed_flop()
        self.flopped_top_two_pair_on_straight_completed_flop1 = self.flopped_top_two_pair_on_straight_completed_flop_gen[0]
        self.flopped_top_two_pair_on_straight_completed_flop2 = self.flopped_top_two_pair_on_straight_completed_flop_gen[1]

        # three pair
        self.flopped_three_pair_generator = self.flopped_three_pair()
        self.flopped_three_pair_flop1 = self.flopped_three_pair_generator[0]
        self.flopped_three_pair_flop2 = self.flopped_three_pair_generator[1]

        # Flopped Sets
        # Overpair helper, check if I have an overpair to the board
        self.overpair_on_flop_generator = self.overpair_on_flop()
        self.overpair_on_flop1 = self.overpair_on_flop_generator[0]
        self.overpair_on_flop2 = self.overpair_on_flop_generator[1]
        self.flopped_two_overpairs_on_flop1 = self.overpair_on_flop_generator[2]
        self.flopped_two_overpairs_on_flop2 = self.overpair_on_flop_generator[3]

        self.flopped_what_set_gen = self.flopped_what_set()
        self.flopped_what_set_flop1 = self.flopped_what_set_gen[0]
        self.flopped_what_set_flop2 = self.flopped_what_set_gen[1]
        self.num_of_set_flopped_flop1 = self.flopped_what_set_gen[2]
        self.num_of_set_flopped_flop2 = self.flopped_what_set_gen[3]

        self.flopped_middle_set_with_top_set_blockers_gen = self.flopped_middle_set_with_top_set_blockers()
        self.flopped_middle_set_with_top_set_blockers_flop1 = self.flopped_middle_set_with_top_set_blockers_gen[0]
        self.flopped_middle_set_with_top_set_blockers_flop2 = self.flopped_middle_set_with_top_set_blockers_gen[1]

        # Top set nothing completed helper
        self.top_set_no_made_flush_straight_generator = self.top_set_no_made_flush_straight_checker()
        self.flopped_top_set_no_made_flush_straight_flop1 = self.top_set_no_made_flush_straight_generator[0]
        self.flopped_top_set_no_made_flush_straight_flop2 = self.top_set_no_made_flush_straight_generator[1]
        self.flopped_top_set_dry_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.dry_flop1 else False
        self.flopped_top_set_dry_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.dry_flop2 else False

        self.flopped_top_set_one_toned_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.flop1_one_toned else False
        self.flopped_top_set_one_toned_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.flop2_one_toned else False

        self.flopped_top_set_two_toned_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.flop1_two_toned else False
        self.flopped_top_set_two_toned_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.flop2_two_toned else False

        # Top set / any set with nut flush draw
        self.flopped_top_or_any_set_nut_flush_draw_generator = self.flopped_top_or_any_set_nut_flush_draw()
        self.flopped_top_set_nut_flush_draw_flop1 = self.flopped_top_or_any_set_nut_flush_draw_generator[0]
        self.flopped_top_set_nut_flush_draw_flop2 = self.flopped_top_or_any_set_nut_flush_draw_generator[1]
        self.flopped_any_set_nut_flush_draw_flop1 = self.flopped_top_or_any_set_nut_flush_draw_generator[2]
        self.flopped_any_set_nut_flush_draw_flop2 = self.flopped_top_or_any_set_nut_flush_draw_generator[3]

        # top set on made straight board
        self.flopped_set_on_made_straight_flop_gen = self.set_on_made_straight_flop()
        self.flopped_top_set_on_made_straight_flop1 = self.flopped_set_on_made_straight_flop_gen[0]
        self.flopped_top_set_on_made_straight_flop2 = self.flopped_set_on_made_straight_flop_gen[1]
        self.flopped_any_set_on_made_straight_flop1 = self.flopped_set_on_made_straight_flop_gen[2]
        self.flopped_any_set_on_made_straight_flop2 = self.flopped_set_on_made_straight_flop_gen[3]

        # Any set on dry / one-toned flop
        self.flopped_any_set_on_dry_flop_gen = self.flopped_any_set_on_dry_flop()
        self.flopped_any_set_on_dry_flop1 = self.flopped_any_set_on_dry_flop_gen[0]
        self.flopped_any_set_on_dry_flop2 = self.flopped_any_set_on_dry_flop_gen[1]

        self.flopped_any_set_on_one_toned_flop_gen = self.flopped_any_set_on_one_toned_flop()
        self.flopped_any_set_on_one_toned_flop1 = self.flopped_any_set_on_one_toned_flop_gen[0]
        self.flopped_any_set_on_one_toned_flop2 = self.flopped_any_set_on_one_toned_flop_gen[1]

        self.flopped_set_on_made_flush_flop_generator = self.set_on_made_flush_flop()
        self.flopped_top_set_on_made_flush_flop1 = self.flopped_set_on_made_flush_flop_generator[0]
        self.flopped_any_set_on_made_flush_flop1 = self.flopped_set_on_made_flush_flop_generator[1]
        self.flopped_top_set_on_made_flush_flop2 = self.flopped_set_on_made_flush_flop_generator[2]
        self.flopped_any_set_on_made_flush_flop2 = self.flopped_set_on_made_flush_flop_generator[3]

        self.flopped_any_set_nothing_completed_flop_generator = self.flopped_any_set_nothing_completed_flop()
        self.flopped_any_set_nothing_completed_flop1 = self.flopped_any_set_nothing_completed_flop_generator[0]
        self.flopped_any_set_nothing_completed_flop2 = self.flopped_any_set_nothing_completed_flop_generator[1]

        self.flopped_top_set_nut_wrap_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.flopped_nut_wrap_on_any_flop1 else False
        self.flopped_top_set_nut_wrap_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.flopped_nut_wrap_on_any_flop2 else False

        self.flopped_any_set_nut_wrap_rainbow_flop1 = True if self.flopped_what_set_flop1 and self.flopped_nut_wrap_on_any_flop1 else False
        self.flopped_any_set_nut_wrap_rainbow_flop2 = True if self.flopped_what_set_flop2 and self.flopped_nut_wrap_on_any_flop2 else False

        # middle or bottom set with nut wrap non-rainbow board
        self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop1 = True if self.flopped_what_set_flop1 in (
            'middle', 'bottom') and self.flopped_nut_wrap_on_any_flop1 and self.is_flush_draw_on_flop1 else False
        self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop2 = True if self.flopped_what_set_flop2 in (
            'middle', 'bottom') and self.flopped_nut_wrap_on_any_flop2 and self.is_flush_draw_on_flop2 else False

        # Middle set but top card on flop is on other flops - I don't have this top card
        self.flopped_middle_set_top_card_on_both_flops_gen = self.flopped_middle_set_top_card_on_both_flops()
        self.flopped_middle_set_top_card_on_both_flops1 = self.flopped_middle_set_top_card_on_both_flops_gen[0]
        self.flopped_middle_set_top_card_on_both_flops2 = self.flopped_middle_set_top_card_on_both_flops_gen[1]


        # Flopped Flush draws
        self.flopped_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[0]
        self.flopped_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[1]
        self.flopped_second_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[2]
        self.flopped_second_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[3]

        self.flopped_any_flush_draw_gen = self.any_flush_draw()
        self.flopped_any_flush_draw_flop1 = True if self.flopped_nut_flush_draw_flop1 or self.flopped_any_flush_draw_gen[0] else False
        self.flopped_any_flush_draw_flop2 = True if self.flopped_nut_flush_draw_flop2 or self.flopped_any_flush_draw_gen[1] else False

        # flopped 10 high flush draw
        self.flopped_flush_draw_ten_high_at_least = self.flopped_flush_draw_ten_high_at_least_flop()
        self.flopped_flush_draw_above_ten_flop1 = self.flopped_flush_draw_ten_high_at_least[0]
        self.flopped_flush_draw_above_ten_flop2 = self.flopped_flush_draw_ten_high_at_least[1]
        # ten or higher flush draw on board paired flop:
        self.flopped_flush_draw_above_ten_with_board_pair_flop1 = self.flopped_flush_draw_ten_high_at_least[2]
        self.flopped_flush_draw_above_ten_with_board_pair_flop2 = self.flopped_flush_draw_ten_high_at_least[3]

        # Same nut flush draw on both flops
        self.flopped_nut_flush_draw_both_flops_gen = self.nut_flush_draw_both_flops()
        self.flopped_same_nut_flush_draw_on_both_flop1_and_flop2 = self.flopped_nut_flush_draw_both_flops_gen[0]

        # inspo: old_bot_run61_scenario12
        # Same second nut flush draw both flops
        self.flopped_same_second_nut_flush_draw_on_both_flop1_and_flop2 = self.flopped_nut_flush_draw_both_flops_gen[1]

        self.seven_flush_draw_or_made_suit_account_for_flop_gen = self.seven_flush_draw_or_made_suit_account_for_flop()
        self.seven_flush_draw_suit_account_for_flop1 = self.seven_flush_draw_or_made_suit_account_for_flop_gen[0]
        self.seven_flush_draw_suit_account_for_flop2 = self.seven_flush_draw_or_made_suit_account_for_flop_gen[1]
        self.seven_flush_completed_suit_account_for_flop1 = self.seven_flush_draw_or_made_suit_account_for_flop_gen[2]
        self.seven_flush_completed_suit_account_for_flop2 = self.seven_flush_draw_or_made_suit_account_for_flop_gen[3]

        self.flopped_nut_flush_draw_any_set_gen = self.nut_flush_draw_any_set()
        self.flopped_nut_flush_draw_top_set_flop1 = self.flopped_nut_flush_draw_any_set_gen[0]
        self.flopped_nut_flush_draw_top_set_flop2 = self.flopped_nut_flush_draw_any_set_gen[1]
        self.flopped_nut_flush_draw_any_set_flop1 = self.flopped_nut_flush_draw_any_set_gen[2]
        self.flopped_nut_flush_draw_any_set_flop2 = self.flopped_nut_flush_draw_any_set_gen[3]

        self.flopped_flush_and_wrap_draws_above_ten_gen = self.flopped_flush_and_wrap_draws_above_ten()
        self.flopped_flush_and_wrap_draws_above_ten_flop1 = self.flopped_flush_and_wrap_draws_above_ten_gen[0]
        self.flopped_flush_and_wrap_draws_above_ten_flop2 = self.flopped_flush_and_wrap_draws_above_ten_gen[1]

        # Backdoor nut flush draw -- inspo bot_run42_scenario5
        self.flopped_backdoor_nut_flush_draw_gen = self.flopped_backdoor_nut_flush_draw()
        self.flopped_backdoor_nut_flush_draw_flop1 = self.flopped_backdoor_nut_flush_draw_gen[0]
        self.flopped_backdoor_nut_flush_draw_flop2 = self.flopped_backdoor_nut_flush_draw_gen[1]
        self.flopped_backdoor_some_flush_draw_flop1 = self.flopped_backdoor_nut_flush_draw_gen[2]
        self.flopped_backdoor_some_flush_draw_flop2 = self.flopped_backdoor_nut_flush_draw_gen[3]

        # Two backdoor flush draws -- inspo bot_run96_scenario2
        self.flopped_two_backdoor_flush_draws_gen = self.flopped_two_backdoor_flush_draws()
        self.flopped_two_backdoor_flush_draws_flop1 = self.flopped_two_backdoor_flush_draws_gen[0]
        self.flopped_two_backdoor_flush_draws_flop2 = self.flopped_two_backdoor_flush_draws_gen[1]

        # Flopped Straight Draws
        self.any_straight_or_wrap_draw_in_my_hand_generator = self.any_straight_or_wrap_draw_in_my_hand()
        self.flopped_any_straight_draw_flop1 = self.any_straight_or_wrap_draw_in_my_hand_generator[0]
        self.flopped_any_straight_draw_flop2 = self.any_straight_or_wrap_draw_in_my_hand_generator[1]
        self.flopped_any_wrap_draw_flop1 = self.any_straight_or_wrap_draw_in_my_hand_generator[2]
        self.flopped_any_wrap_draw_flop2 = self.any_straight_or_wrap_draw_in_my_hand_generator[3]
        self.flopped_any_straight_or_wrap_draw_flop1 = True if self.flopped_any_straight_draw_flop1 or self.flopped_any_wrap_draw_flop1 else False
        self.flopped_any_straight_or_wrap_draw_flop2 = True if self.flopped_any_straight_draw_flop2 or self.flopped_any_wrap_draw_flop2 else False

        # Nut straight draw(s)
        self.flopped_nut_straight_draws_generator = self.flopped_nut_straight_draws()
        self.flopped_nut_straight_draw_flop1 = self.flopped_nut_straight_draws_generator[0]
        self.flopped_nut_straight_draw_flop2 = self.flopped_nut_straight_draws_generator[1]

        # Inside straight draw
        self.flopped_inside_straight_draw_on_flop_gen = self.inside_straight_draw_on_flop()
        self.flopped_inside_straight_draw_on_flop1 = self.flopped_inside_straight_draw_on_flop_gen[0]
        self.flopped_inside_straight_draw_on_flop2 = self.flopped_inside_straight_draw_on_flop_gen[1]

        # Two inside NUT straight draws, e.g. 10 6 4 on flop and 8 7 in my hand
        self.flopped_two_inside_nut_straight_draws_on_flop_gen = self.two_inside_nut_straight_draws_on_flop()
        self.flopped_two_inside_nut_straight_draws_on_flop1 = self.flopped_two_inside_nut_straight_draws_on_flop_gen[0]
        self.flopped_two_inside_nut_straight_draws_on_flop2 = self.flopped_two_inside_nut_straight_draws_on_flop_gen[1]


        # Special case - straight draw on straight completed flop
        # e.g. 2 5 6, and i have 7 8
        # Checked that if I have 2 3 in my hand it won't cound.
        self.flopped_any_straight_draw_on_straight_completed_flop_gen = self.flopped_any_straight_draw_on_straight_completed_flop()
        self.flopped_any_straight_draw_straight_completed_flop1 = self.flopped_any_straight_draw_on_straight_completed_flop_gen[0]
        self.flopped_any_straight_draw_straight_completed_flop2 = self.flopped_any_straight_draw_on_straight_completed_flop_gen[1]

        # backdoor wrap draw; inspo - bot_run46_scenario4
        self.flopped_backdoor_wrap_on_flop_gen = self.flopped_backdoor_wrap_on_flop()
        self.flopped_backdoor_wrap_on_flop1 = self.flopped_backdoor_wrap_on_flop_gen[0]
        self.flopped_backdoor_wrap_on_flop2 = self.flopped_backdoor_wrap_on_flop_gen[1]
        
        # Special case - similar to above but NOT nutted straight draw
        # e.g. 7 8 9, and I have 8 10 or 9 10.
        # only open-ended 'nutted' so on the above example, 11 10 won't count, neither will 6 7 or 5 7
        self.flopped_non_nutted_straight_draw_on_straight_completed_flop_gen = self.flopped_non_nutted_straight_draw_on_straight_completed_flop_gen()
        self.flopped_non_nutted_straight_draw_on_straight_completed_flop1 = self.flopped_non_nutted_straight_draw_on_straight_completed_flop_gen[0]
        self.flopped_non_nutted_straight_draw_on_straight_completed_flop2 = self.flopped_non_nutted_straight_draw_on_straight_completed_flop_gen[1]

        # Straight blockers
        self.two_same_straight_blockers_flop_gen = self.two_same_straight_blockers_flop()
        self.two_same_straight_blockers_accounted_for_flop1 = self.two_same_straight_blockers_flop_gen[0]
        self.two_same_straight_blockers_accounted_for_flop2 = self.two_same_straight_blockers_flop_gen[1]
        self.two_straight_blockers_num_flop1 = self.two_same_straight_blockers_flop_gen[2]
        self.two_straight_blockers_num_flop2 = self.two_same_straight_blockers_flop_gen[3]

        # Inspo: old_bot_run5_scenario1
        # snips2_scenario3
        self.three_straight_blockers_same_num_flop_gen = self.three_straight_blockers_same_num_flop()
        self.three_straight_blockers_same_num_flop1 = self.three_straight_blockers_same_num_flop_gen[0]
        self.three_straight_blockers_same_num_flop2 = self.three_straight_blockers_same_num_flop_gen[1]

        self.any_two_straight_blockers_flop_gen = self.any_two_straight_blockers_flop()
        self.any_two_straight_blockers_accounted_for_flop1 = self.any_two_straight_blockers_flop_gen[0]
        self.any_two_straight_blockers_accounted_for_flop2 = self.any_two_straight_blockers_flop_gen[1]

        self.open_ended_straight_flop1_non_rainbow = self.any_straight_or_wrap_draw_in_my_hand_generator[0]
        self.open_ended_straight_flop2_non_rainbow = self.any_straight_or_wrap_draw_in_my_hand_generator[1]

        # Inside straight draw + overpair
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen = self.flopped_inside_straight_draw_and_overpair_one_toned_flop()
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop1 = self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen[0]
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop2 = self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen[1]

        self.flopped_any_flush_inside_straight_flop_gen = self.flopped_any_flush_inside_straight_flop()
        self.flopped_any_flush_with_inside_straight_draw_flop1 = self.flopped_any_flush_inside_straight_flop_gen[0]
        self.flopped_any_flush_with_inside_straight_draw_flop2 = self.flopped_any_flush_inside_straight_flop_gen[1]

        self.flopped_second_nut_flush_draw_and_nut_straight_draw_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.flopped_nut_straight_draw_flop1 else False
        self.flopped_second_nut_flush_draw_and_nut_straight_draw_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.flopped_nut_straight_draw_flop2 else False

        self.flopped_second_nut_flush_draw_and_inside_straight_draw_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.flopped_inside_straight_draw_on_flop1 else False
        self.flopped_second_nut_flush_draw_and_inside_straight_draw_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.flopped_inside_straight_draw_on_flop2 else False

        self.flopped_inside_straight_draw_with_flush_draw_above_ten_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flopped_flush_draw_above_ten_flop1 else False
        self.flopped_inside_straight_draw_with_flush_draw_above_ten_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flopped_flush_draw_above_ten_flop2 else False

        self.flopped_non_nut_straight_draw_on_straight_complete_flop_with_flush_draw_above_ten_flop1 = True if self.flopped_flush_draw_above_ten_flop1 and self.flopped_non_nutted_straight_draw_on_straight_completed_flop1 else False
        self.flopped_non_nut_straight_draw_on_straight_complete_flop_with_flush_draw_above_ten_flop2 = True if self.flopped_flush_draw_above_ten_flop2 and self.flopped_non_nutted_straight_draw_on_straight_completed_flop2 else False
        

        self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap = self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop()
        self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop1 = self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap[0]
        self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop2 = self.flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap[1]

        self.flopped_second_nut_flush_draw_on_straight_completed_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.is_straight_completed_on_flop1 else False
        self.flopped_second_nut_flush_draw_on_straight_completed_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.is_straight_completed_on_flop2 else False

        # Flopped wrap draws
        # AKQJ10 wrap draw helper
        self.AKQJ10_wrap_generator = self.AKQJ10_wrap()
        self.AKQJ10_wrap_on_rainbow_flop1_board = self.AKQJ10_wrap_generator[0]
        self.AKQJ10_wrap_on_rainbow_flop2_board = self.AKQJ10_wrap_generator[1]
        self.AKQJ10_wrap_with_flush_redraw_flop1 = self.AKQJ10_wrap_generator[2]
        self.AKQJ10_wrap_with_flush_redraw_flop2 = self.AKQJ10_wrap_generator[3]
        self.AKQJ10_wrap_flop1 = self.AKQJ10_wrap_generator[4]
        self.AKQJ10_wrap_flop2 = self.AKQJ10_wrap_generator[5]
        

        # Wrap draw helper (N.B. If I have nut wrap I nullify non-nut wrap below)
        self.flopped_nut_wrap_on_non_rainbow_board_flop1 = self.flopped_nut_wrap_on_flop_generator[2]
        self.flopped_nut_wrap_on_non_rainbow_board_flop2 = self.flopped_nut_wrap_on_flop_generator[3]

        # Inspo: old_bor_run7_scenario9
        # Four card wrap, e.g. J 7 5 and I have 10 9 8 6
        self.flopped_four_card_nut_wrap_on_flop_gen = self.flopped_four_card_nut_wrap_on_flop()
        self.flopped_four_card_nut_wrap_on_flop1 = self.flopped_four_card_nut_wrap_on_flop_gen[0]
        self.flopped_four_card_nut_wrap_on_flop2 = self.flopped_four_card_nut_wrap_on_flop_gen[1]

        # wrap non-dominated helper
        self.flopped_any_wrap_non_dominated_on_rainbow_board_gen = self.flopped_any_wrap_non_dominated_on_rainbow_board()
        self.flopped_any_wrap_non_dominated_on_rainbow_board_flop1 = self.flopped_any_wrap_non_dominated_on_rainbow_board_gen[0]
        self.flopped_any_wrap_non_dominated_on_rainbow_board_flop2 = self.flopped_any_wrap_non_dominated_on_rainbow_board_gen[1]

        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator = self.wrap_top_two_pair_or_two_pair_with_top_pair()
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = \
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator[0]
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = \
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator[1]

        self.any_wrap_flopped_any_flush_draw_flop1 = True if self.flopped_any_flush_draw_flop1 and self.flopped_any_straight_or_wrap_draw_flop1 else False
        self.any_wrap_flopped_any_flush_draw_flop2 = True if self.flopped_any_flush_draw_flop2 and self.flopped_any_straight_or_wrap_draw_flop2 else False


        # Flopped Two Pairs
        self.over_pair_non_completed_flop_generator = self.over_pair_non_completed_flop()
        self.over_pair_non_completed_flop1 = self.over_pair_non_completed_flop_generator[0]
        self.over_pair_non_completed_flop2 = self.over_pair_non_completed_flop_generator[1]

        # Helper function for pairs
        self.flopped_pair_of_aces_one_toned_or_dry_flop_gen = self.flopped_pair_of_aces_one_toned_or_dry_flop()
        self.flopped_pair_of_aces_one_toned_or_dry_flop1 = self.flopped_pair_of_aces_one_toned_or_dry_flop_gen[0]
        self.flopped_pair_of_aces_one_toned_or_dry_flop2 = self.flopped_pair_of_aces_one_toned_or_dry_flop_gen[1]


        # top pair on one-toned flop where top pair is above 10, and two other cards above 10 with one being ace

        # top two pair above 10 helper- it is used in two places below at least
        self.top_two_pair_above_ten_generator = self.top_two_pair_above_ten()
        self.flopped_top_two_pair_above_ten_flop1 = self.top_two_pair_above_ten_generator[0]
        self.flopped_top_two_pair_above_ten_flop2 = self.top_two_pair_above_ten_generator[1]

        # two pair with ace or king helper (any non-completed board)
        self.top_two_pair_with_ace_or_king_flop_gen = self.top_two_pair_with_ace_or_king_flop()
        self.top_two_pair_with_ace_or_king_flop1 = self.top_two_pair_with_ace_or_king_flop_gen[0]
        self.top_two_pair_with_ace_or_king_flop2 = self.top_two_pair_with_ace_or_king_flop_gen[1]

        # two pair with ace or king helper - it is used in two places at least below
        self.top_two_pair_with_ace_or_king_one_toned_flop_gen = self.top_two_pair_with_ace_or_king_one_toned_flop()
        self.top_two_pair_with_ace_or_king_one_toned_flop1 = self.top_two_pair_with_ace_or_king_one_toned_flop_gen[0]
        self.top_two_pair_with_ace_or_king_one_toned_flop2 = self.top_two_pair_with_ace_or_king_one_toned_flop_gen[1]

        self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop_gen = self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop()
        self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1 = \
            self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop_gen[0]
        self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2 = \
            self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop_gen[1]

        # top two pair nut flush draw helper
        self.flopped_top_two_pair_with_nut_flush_draw_generator = self.flopped_top_two_pair_with_nut_flush_draw()
        self.flopped_top_two_pair_with_nut_flush_draw_flop1 = self.flopped_top_two_pair_with_nut_flush_draw_generator[0]
        self.flopped_top_two_pair_with_nut_flush_draw_flop2 = self.flopped_top_two_pair_with_nut_flush_draw_generator[1]

        # top two pair AK or AQ
        self.flopped_top_two_pair_AK_gen = self.flopped_top_two_pair_AK()
        self.flopped_top_two_pair_AK_flop1 = self.flopped_top_two_pair_AK_gen[0]
        self.flopped_top_two_pair_AK_flop2 = self.flopped_top_two_pair_AK_gen[1]
        self.flopped_top_two_pair_AQ_gen = self.flopped_top_two_pair_AQ()
        self.flopped_top_two_pair_AQ_flop1 = self.flopped_top_two_pair_AQ_gen[0]
        self.flopped_top_two_pair_AQ_flop2 = self.flopped_top_two_pair_AQ_gen[1]

        self.top_two_pair_with_nut_flush_draw_on_straight_completed_flop_gen = self.top_two_pair_with_nut_flush_draw_on_straight_completed_flop()
        self.flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop1 = self.top_two_pair_with_nut_flush_draw_on_straight_completed_flop_gen[0]
        self.flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop2 = self.top_two_pair_with_nut_flush_draw_on_straight_completed_flop_gen[1]

        self.flopped_top_two_pair_above_ten_some_straight_draw_flop1 = True if self.flopped_top_two_pair_above_ten_flop1 and self.flopped_any_straight_draw_flop1 else False
        self.flopped_top_two_pair_above_ten_some_straight_draw_flop2 = True if self.flopped_top_two_pair_above_ten_flop2 and self.flopped_any_straight_draw_flop2 else False

        self.flopped_top_two_pair_with_nut_flush_draw_flop1 = self.flopped_top_two_pair_with_nut_flush_draw_generator[0]
        self.flopped_top_two_pair_with_nut_flush_draw_flop2 = self.flopped_top_two_pair_with_nut_flush_draw_generator[1]

        self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop_gen = self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop()
        self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop1 = self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop_gen[0]
        self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop2 = self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop_gen[1]

        self.flopped_top_two_pair_top_pair_other_flop_flop1 = True if self.flopped_top_two_pair_flop1 and self.flop1_nums[0] in self.flop2_nums else False
        self.flopped_top_two_pair_top_pair_other_flop_flop2 = True if self.flopped_top_two_pair_flop2 and self.flop2_nums[0] in self.flop1_nums else False
        
        self.two_pair_ace_king_no_three_bet_pre_flop_generator = self.two_pair_ace_king_no_three_bet_pre_flop(extra_information)
        self.two_pair_ace_king_no_three_bet_pre_flop1 = self.two_pair_ace_king_no_three_bet_pre_flop_generator[0]
        self.two_pair_ace_king_no_three_bet_pre_flop2 = self.two_pair_ace_king_no_three_bet_pre_flop_generator[1]

        self.flopped_top_two_pair_above_ten_flop1 = self.top_two_pair_above_ten_generator[0]
        self.flopped_top_two_pair_above_ten_flop2 = self.top_two_pair_above_ten_generator[1]
        # Above isn't nullified
        self.flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop1 = True if self.flopped_top_two_pair_above_ten_flop1 and self.flop1_one_toned else False
        self.flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop2 = True if self.flopped_top_two_pair_above_ten_flop2 and self.flop2_one_toned else False

        self.flopped_top_two_pair_and_flush_draw_flop1 = True if self.flopped_top_two_pair_flop1 and self.flopped_any_flush_draw_flop1 else False
        self.flopped_top_two_pair_and_flush_draw_flop2 = True if self.flopped_top_two_pair_flop2 and self.flopped_any_flush_draw_flop2 else False

        self.flopped_nut_flush_draw_two_pair_with_top_pair_flop1 = True if self.flopped_two_pair_with_top_pair_flop1 and self.flopped_nut_flush_draw_flop1 else False
        self.flopped_nut_flush_draw_two_pair_with_top_pair_flop2 = True if self.flopped_two_pair_with_top_pair_flop2 and self.flopped_nut_flush_draw_flop2 else False

        # See bot_run23_recent_scenario5
        self.flopped_top_pair_with_4_overcards_do_not_complete_straight = self.flopped_top_pair_with_4_overcards_do_not_complete_straight()
        self.flopped_top_pair_with_4_overcards_do_not_complete_straight_flop1 = self.flopped_top_pair_with_4_overcards_do_not_complete_straight[0]
        self.flopped_top_pair_with_4_overcards_do_not_complete_straight_flop2 = self.flopped_top_pair_with_4_overcards_do_not_complete_straight[1]

        # flopped top pair with overs that do not complete straight, other two flop cards are low
        # e.g. J 3 4 and I have A Q J 10 7 5
        # Inspiration for this is nbr_23_scenario9
        self.flopped_top_pair_with_three_overs_to_two_low_nums_gen = self.flopped_top_pair_with_three_overs_to_two_low_nums()
        self.flopped_top_pair_with_three_overs_to_two_low_nums_flop1 = self.flopped_top_pair_with_three_overs_to_two_low_nums_gen[0]
        self.flopped_top_pair_with_three_overs_to_two_low_nums_flop2 = self.flopped_top_pair_with_three_overs_to_two_low_nums_gen[1]

        # Flopped made flushes
        self.how_nutted_is_my_flush_generator = self.how_nutted_is_my_flush()
        self.how_nutted_is_my_flush_flop1 = self.how_nutted_is_my_flush_generator[0]
        self.how_nutted_is_my_flush_flop2 = self.how_nutted_is_my_flush_generator[1]

        self.flopped_nut_flush_check_on_flop_gen = self.nut_flush_check()
        self.flopped_nut_flush_flop1 = self.flopped_nut_flush_check_on_flop_gen[0]
        self.flopped_nut_flush_flop2 = self.flopped_nut_flush_check_on_flop_gen[1]

        self.second_nut_flush_check_on_flop_generator = self.second_nut_flush_check()
        self.flopped_second_nut_flush_flop1 = self.second_nut_flush_check_on_flop_generator[0]
        self.flopped_second_nut_flush_flop2 = self.second_nut_flush_check_on_flop_generator[1]

        self.flopped_any_flush_flop_generator = self.flopped_any_flush()
        self.flopped_any_flush_flop1 = self.flopped_any_flush_flop_generator[0]
        self.flopped_any_flush_flop2 = self.flopped_any_flush_flop_generator[1]

        self.flopped_flush_above_ten = self.flopped_flush_above_ten_flop()
        self.flopped_flush_above_ten_flop1 = self.flopped_flush_above_ten[0]
        self.flopped_flush_above_ten_flop2 = self.flopped_flush_above_ten[1]

        self.flopped_nut_flush_blocker_gen = self.flopped_nut_flush_blocker()
        self.flopped_nut_flush_blocker_flop1 = self.flopped_nut_flush_blocker_gen[0]
        self.flopped_nut_flush_blocker_flop2 = self.flopped_nut_flush_blocker_gen[1]

        self.flopped_nut_flush_draw_blocker_gen = self.flopped_nut_flush_draw_blocker()
        self.flopped_nut_flush_draw_blocker_flop1 = self.flopped_nut_flush_draw_blocker_gen[0]
        self.flopped_nut_flush_draw_blocker_flop2 = self.flopped_nut_flush_draw_blocker_gen[1]

        self.flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.flopped_two_pair_with_top_pair_flop1 else False
        self.flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.flopped_two_pair_with_top_pair_flop2 else False

        # Flopped Trips and Houses
        self.trips_checker_generator = self.trips_checker()
        self.flopped_trips_tcp_three_more_overcards_flop1 = self.trips_checker_generator[0]
        self.flopped_trips_tcp_three_more_overcards_flop2 = self.trips_checker_generator[1]
        self.flopped_trips_tcp_less_than_three_more_overcards_flop1 = self.trips_checker_generator[2]
        self.flopped_trips_tcp_less_than_three_more_overcards_flop2 = self.trips_checker_generator[3]
        self.flopped_non_top_card_paired_trips_three_more_overcards_flop1 = self.trips_checker_generator[4]
        self.flopped_non_top_card_paired_trips_three_more_overcards_flop2 = self.trips_checker_generator[5]
        self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop1 = self.trips_checker_generator[6]
        self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop2 = self.trips_checker_generator[7]

        # N.B. 4 or more overcards on flop means 48% of hitting one by the river
        self.flopped_trips_tcp_four_more_overcards = self.flopped_trips_tcp_four_more_overcards_flop()
        self.flopped_trips_tcp_four_more_overcards_flop1 = self.flopped_trips_tcp_four_more_overcards[0]
        self.flopped_trips_tcp_four_more_overcards_flop2 = self.flopped_trips_tcp_four_more_overcards[1]

        # Rating trips 6 made - move down here so nothing crashes
        self.flopped_trips_flop1 = True if (
                self.flopped_trips_tcp_three_more_overcards_flop1 or self.flopped_trips_tcp_less_than_three_more_overcards_flop1 or self.flopped_non_top_card_paired_trips_three_more_overcards_flop1 or self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop1) else False
        self.flopped_trips_flop2 = True if (
                self.flopped_trips_tcp_three_more_overcards_flop2 or self.flopped_trips_tcp_less_than_three_more_overcards_flop2 or self.flopped_non_top_card_paired_trips_three_more_overcards_flop2 or self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop2) else False
        self.flopped_trips_tcp_flop1 = True if self.flopped_trips_tcp_three_more_overcards_flop1 or self.flopped_trips_tcp_less_than_three_more_overcards_flop1 else False
        self.flopped_trips_tcp_flop2 = True if self.flopped_trips_tcp_three_more_overcards_flop2 or self.flopped_trips_tcp_less_than_three_more_overcards_flop2 else False

        # underhouse helper
        self.flopped_underhouse_generator = self.flopped_under_house()
        self.flopped_underhouse_flop1 = self.flopped_underhouse_generator[0]
        self.flopped_underhouse_flop2 = self.flopped_underhouse_generator[1]

        # nut house with overhouse avail HELPER
        self.flopped_house_with_overhouse_avail_generator = self.flopped_house_with_overhouse_avail()
        self.flopped_house_with_overhouse_avail_flop1 = self.flopped_house_with_overhouse_avail_generator[0]
        self.flopped_house_with_overhouse_avail_flop2 = self.flopped_house_with_overhouse_avail_generator[1]

        # Nut house lower card paired, non - paired card is onother flop too
        self.flopped_nut_house_lower_card_paired_gen = self.flopped_nut_house_lower_card_paired()
        self.flopped_nut_house_lower_card_paired_flop1 = self.flopped_nut_house_lower_card_paired_gen[0]
        self.flopped_nut_house_lower_card_paired_flop2 = self.flopped_nut_house_lower_card_paired_gen[1]

        # nut house helper
        self.nut_house_on_flop_generator = self.check_nut_house_on_flop()
        self.flopped_nut_house_on_flop1 = self.nut_house_on_flop_generator[0] # I removed flopped_nut_house_lower_card_paired_flop1
        self.flopped_nut_house_on_flop2 = self.nut_house_on_flop_generator[1]

        # nut house LOCKED - where paired card is 10 or higher, and non-paired card is 9 or higher
        self.flopped_locked_nut_house_on_flop = self.flopped_locked_house()
        self.flopped_locked_nut_house_on_flop1 = self.flopped_locked_nut_house_on_flop[0]
        self.flopped_locked_nut_house_on_flop2 = self.flopped_locked_nut_house_on_flop[1]

        self.flopped_locked_nut_house_with_overhouse_avail_flop = self.flopped_locked_nut_house_with_overhouse_avail()
        self.flopped_locked_nut_house_with_overhouse_avail_flop1 = self.flopped_locked_nut_house_with_overhouse_avail_flop[0]
        self.flopped_locked_nut_house_with_overhouse_avail_flop2 = self.flopped_locked_nut_house_with_overhouse_avail_flop[1]

        # Similar to above, but only where non-paired card is 11 or higher, and bcp
        self.flopped_locked_house_bcp_above_queen_gen = self.flopped_locked_house_bcp_above_queen()
        self.flopped_locked_house_bcp_above_queen_flop1 = self.flopped_locked_house_bcp_above_queen_gen[0]
        self.flopped_locked_house_bcp_above_queen_flop2 = self.flopped_locked_house_bcp_above_queen_gen[1]

        # trips top card paired non-shared
        self.flopped_trips_tcp_not_shared_flop_gen = self.trips_tcp_not_shared_flop()
        self.flopped_trips_tcp_not_shared_flop1 = self.flopped_trips_tcp_not_shared_flop_gen[0]
        self.flopped_trips_tcp_not_shared_flop2 = self.flopped_trips_tcp_not_shared_flop_gen[1]
        # trips bottom card paired non-shared
        self.flopped_trips_bcp_not_shared_flop_gen = self.trips_bcp_not_shared_flop()
        self.flopped_trips_bcp_not_shared_flop1 = self.flopped_trips_bcp_not_shared_flop_gen[0]
        self.flopped_trips_bcp_not_shared_flop2 = self.flopped_trips_bcp_not_shared_flop_gen[1]

        # house bottom card paired non-shared e.g. 8 5 5 on flop and I have 8 5, and 5 on other flop
        self.house_bcp_not_shared_flop_generator = self.house_bcp_not_shared_flop()
        self.house_bcp_not_shared_flop1 = self.house_bcp_not_shared_flop_generator[0]
        self.house_bcp_not_shared_flop2 = self.house_bcp_not_shared_flop_generator[1]

        # trips bottom card paired
        self.flopped_trips_bcp_gen = self.trips_bcp()
        self.flopped_trips_bcp_flop1 = self.flopped_trips_bcp_gen[0]
        self.flopped_trips_bcp_flop2 = self.flopped_trips_bcp_gen[1]

        # nut house with overhouse avail
        self.flopped_house_with_overhouse_avail_flop1 = self.flopped_house_with_overhouse_avail_generator[0]
        self.flopped_house_with_overhouse_avail_flop2 = self.flopped_house_with_overhouse_avail_generator[1]

        self.flopped_overhouse_check_on_flop_gen = self.over_house_check()
        self.flopped_overhouse_on_flop1 = self.flopped_overhouse_check_on_flop_gen[0]
        self.flopped_overhouse_on_flop2 = self.flopped_overhouse_check_on_flop_gen[1]

        self.flopped_quads_check_gen = self.quads_checker()
        self.flopped_quads_flop1 = self.flopped_quads_check_gen[0]
        self.flopped_quads_flop2 = self.flopped_quads_check_gen[1]

        self.flopped_nut_house_not_shared_gen = self.nut_house_not_shared()
        self.flopped_nut_house_not_shared_flop1 = self.flopped_nut_house_not_shared_gen[0]
        self.flopped_nut_house_not_shared_flop2 = self.flopped_nut_house_not_shared_gen[1]


        # Flopped Nut Straights
        self.flopped_nut_straight_with_house_or_flush_redraw_generator = self.flopped_nut_straight_with_house_or_flush_redraw()
        self.flopped_nut_straight_with_house_or_flush_redraw_flop1 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[0]
        self.flopped_nut_straight_with_house_or_flush_redraw_flop2 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[1]

        self.nut_straight_with_AKQJ10_generator = self.nut_straight_with_AKQJ10()
        self.nut_straight_with_AKQJ10_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[0]
        self.nut_straight_with_AKQJ10_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[1]
        self.nut_straight_with_AKQJ10_non_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[2]
        self.nut_straight_with_AKQJ10_non_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[3]

        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw()
        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1 = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator[0]
        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2 = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator[1]

        self.nut_straight_on_closed_rainbow_board_generator = self.nut_straight_on_closed_rainbow_board()
        self.nut_straight_on_closed_rainbow_board_flop1 = self.nut_straight_on_closed_rainbow_board_generator[0]
        self.nut_straight_on_closed_rainbow_board_flop2 = self.nut_straight_on_closed_rainbow_board_generator[1]

        self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw()
        self.nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator[0]
        self.nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator[1]
        self.flopped_nut_straight_generator = self.flopped_nut_straight()
        self.flopped_nut_straight_flop1 = self.flopped_nut_straight_generator[0]
        self.flopped_nut_straight_flop2 = self.flopped_nut_straight_generator[1]
        # Worth detecting if I have second nut straight or some straight
        self.flopped_second_nut_straight_generator = self.flopped_second_nut_straight()
        self.flopped_second_nut_straight_flop1 = self.flopped_second_nut_straight_generator[0]
        self.flopped_second_nut_straight_flop2 = self.flopped_second_nut_straight_generator[1]
        self.flopped_some_straight_generator = self.flopped_some_straight()
        self.flopped_some_straight_flop1 = self.flopped_some_straight_generator[0]
        self.flopped_some_straight_flop2 = self.flopped_some_straight_generator[1]

        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop()
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 = \
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[0]
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 = \
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[1]

        self.flopped_nut_straight_with_nut_wrap_redraw_any_flop1 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[2]
        self.flopped_nut_straight_with_nut_wrap_redraw_any_flop2 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[3]

        # nut straight on non-rainbow or OPEN straight; but not both (if both then straight is very weak)
        self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen = self.flopped_nut_straight_on_open_or_non_rainbow_flop()
        self.flopped_nut_straight_on_open_or_non_rainbow_flop1 = self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen[0]
        self.flopped_nut_straight_on_open_or_non_rainbow_flop2 = self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen[1]

        self.flopped_nut_straight_closed_non_rainbow_flop_no_flush_redraw_gen = self.nut_straight_closed_non_rainbow_flop_no_flush_redraw()
        self.flopped_nut_straight_closed_non_rainbow_flop1_no_flush_redraw = self.flopped_nut_straight_closed_non_rainbow_flop_no_flush_redraw_gen[0]
        self.flopped_nut_straight_closed_non_rainbow_flop2_no_flush_redraw = self.flopped_nut_straight_closed_non_rainbow_flop_no_flush_redraw_gen[1]

        # Straight helper for semi-bluff I have set on one flop
        # which completes CLOSED straight on other flop
        # Bot_run42_scenario8
        self.flopped_set_completing_closed_straight_other_flop_gen = self.flopped_set_completing_closed_straight_other_flop()
        self.flopped_set_flop1_completing_closed_straight_flop2 = self.flopped_set_completing_closed_straight_other_flop_gen[0]
        self.flopped_set_flop2_completing_closed_straight_flop1 = self.flopped_set_completing_closed_straight_other_flop_gen[1]
        
        # Straight flush check
        self.flopped_straight_flush_on_either_flops = self.straight_flush()

        # MONSTER DRAW
        # 1) nut flush draw any wrap or straight draw
        # 2) nut flush draw and nut wrap draw
        # 3) nut flush draw and nut straight draw
        self.flopped_nut_flush_draw_any_wrap_gen = self.nut_flush_draw_any_wrap_or_straight()
        self.flopped_nut_flush_draw_any_wrap_flop1 = self.flopped_nut_flush_draw_any_wrap_gen[0]
        self.flopped_nut_flush_draw_any_wrap_flop2 = self.flopped_nut_flush_draw_any_wrap_gen[1]

        self.flopped_nut_flush_nut_wrap_gen = self.nut_flush_nut_wrap_draw()
        self.flopped_nut_flush_nut_wrap_flop1 = self.flopped_nut_flush_nut_wrap_gen[0]
        self.flopped_nut_flush_nut_wrap_flop2 = self.flopped_nut_flush_nut_wrap_gen[1]

        self.flopped_open_ended_nut_straight_draw_flop_gen = self.open_ended_nut_straight_draw_flop()
        self.flopped_open_ended_nut_straight_draw_flop1 = self.flopped_open_ended_nut_straight_draw_flop_gen[0]
        self.flopped_open_ended_nut_straight_draw_flop2 = self.flopped_open_ended_nut_straight_draw_flop_gen[1]

        self.flopped_nut_flush_draw_and_open_ended_straight_gen = self.nut_flush_draw_and_open_ended_straight()
        self.flopped_nut_flush_draw_and_open_ended_straight_flop1 = self.flopped_nut_flush_draw_and_open_ended_straight_gen[0]
        self.flopped_nut_flush_draw_and_open_ended_straight_flop2 = self.flopped_nut_flush_draw_and_open_ended_straight_gen[1]

        self.AKQJ10_wrap_nut_flush_draw_generator = self.AKQJ10_wrap_nut_flush_draw()
        self.AKQJ10_wrap_nut_flush_draw_flop1 = self.AKQJ10_wrap_nut_flush_draw_generator[0]
        self.AKQJ10_wrap_nut_flush_draw_flop2 = self.AKQJ10_wrap_nut_flush_draw_generator[1]

        self.flopped_nut_flush_draw_inside_straight_draw_flop_gen = self.nut_flush_draw_inside_straight_draw_flop()
        self.flopped_nut_flush_draw_inside_straight_draw_flop1 = self.flopped_nut_flush_draw_inside_straight_draw_flop_gen[0]
        self.flopped_nut_flush_draw_inside_straight_draw_flop2 = self.flopped_nut_flush_draw_inside_straight_draw_flop_gen[1]

    def my_hand_ratings_on_both_flops(self, extra_information):
        """
        N.B. As a reminder, something like flopped_top_set_nut_flush_draw_flop1 I initially took out of monster_draw since
        it is considered on its own, but you still want it there because if you are in functions like flush_completed,
        or any completed flop for that matter,
        it won't be considered unless you add it to the below.
        """
        hand_ratings_flop1_made = dict()
        hand_ratings_flop2_made = dict()
        hand_ratings_flop1_draw = dict()
        hand_ratings_flop2_draw = dict()

        hand_ratings_flop1_made['made_hand_wont_change'] = dict()
        hand_ratings_flop1_made['made_hand_unlikely_to_change'] = dict()
        hand_ratings_flop1_made['made_nuts_but_likely_to_change'] = dict()
        hand_ratings_flop1_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_flop1_draw['monster_draw'] = dict()
        hand_ratings_flop1_draw['weak_draw'] = dict()
        hand_ratings_flop1_draw['strong_draw'] = dict()

        hand_ratings_flop2_made['made_hand_wont_change'] = dict()
        hand_ratings_flop2_made['made_hand_unlikely_to_change'] = dict()
        hand_ratings_flop2_made['made_nuts_but_likely_to_change'] = dict()
        hand_ratings_flop2_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_flop2_draw['monster_draw'] = dict()
        hand_ratings_flop2_draw['weak_draw'] = dict()
        hand_ratings_flop2_draw['strong_draw'] = dict()

        # WEAK DRAW
        # flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_nut_wrap_on_non_rainbow_board_flop1'] = self.flopped_nut_wrap_on_non_rainbow_board_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_any_straight_draw_flop1'] = self.flopped_any_straight_draw_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_nut_flush_draw_flop1'] = self.flopped_nut_flush_draw_flop1
        hand_ratings_flop1_draw['weak_draw']['any_wrap_flopped_any_flush_draw_flop1'] = self.any_wrap_flopped_any_flush_draw_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_any_straight_draw_straight_completed_flop1'] = self.flopped_any_straight_draw_straight_completed_flop1
        # TODO: change below such that hitting your top set won't complete any straights****
        hand_ratings_flop1_draw['weak_draw']['flopped_inside_straight_draw_and_overpair_one_toned_flop1'] = self.flopped_inside_straight_draw_and_overpair_one_toned_flop1
        # PLAYING THIS FOR THE TWO PAIR TO PAIR? I LIKE IT, AS LONG AS I HAVE TOP PAIR IT IS DRAWING TO THE NUTS****ish
        hand_ratings_flop1_draw['weak_draw']['flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop1'] = self.flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop1

        # flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_nut_wrap_on_non_rainbow_board_flop2'] = self.flopped_nut_wrap_on_non_rainbow_board_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_any_straight_draw_flop2'] = self.flopped_any_straight_draw_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_nut_flush_draw_flop2'] = self.flopped_nut_flush_draw_flop2
        hand_ratings_flop2_draw['weak_draw']['any_wrap_flopped_any_flush_draw_flop2'] = self.any_wrap_flopped_any_flush_draw_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_any_straight_draw_straight_completed_flop2'] = self.flopped_any_straight_draw_straight_completed_flop2
        # TODO: change below such that hitting your top set won't complete any straights****
        hand_ratings_flop2_draw['weak_draw']['flopped_inside_straight_draw_and_overpair_one_toned_flop2'] = self.flopped_inside_straight_draw_and_overpair_one_toned_flop2
        # PLAYING THIS FOR THE TWO PAIR TO PAIR? I LIKE IT, AS LONG AS I HAVE TOP PAIR IT IS DRAWING TO THE NUTS****ish
        hand_ratings_flop2_draw['weak_draw']['flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop2'] = self.flopped_second_nut_flush_draw_with_two_pair_with_top_pair_flop2
        
        # STRONG DRAW
        # flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_any_wrap_non_dominated_on_rainbow_board_flop1'] = self.flopped_any_wrap_non_dominated_on_rainbow_board_flop1
        # See bot_run22 scenario2, AKQJ10 wrap on non-rainbow when I don't have flush draw is not strong.
        hand_ratings_flop1_draw['strong_draw']['AKQJ10_wrap_on_rainbow_flop1_board'] = self.AKQJ10_wrap_on_rainbow_flop1_board
        hand_ratings_flop1_draw['strong_draw']['AKQJ10_wrap_with_flush_draw_flop1'] = True if self.AKQJ10_wrap_flop1 and self.flopped_any_flush_draw_flop1 else False
        hand_ratings_flop1_draw['strong_draw']['flopped_nut_flush_draw_two_pair_with_top_pair_flop1'] = self.flopped_nut_flush_draw_two_pair_with_top_pair_flop1
        hand_ratings_flop1_draw['strong_draw']['top_set_on_made_straight_flop1'] = self.flopped_top_set_on_made_straight_flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_second_nut_flush_draw_and_straight_flop1'] = self.flopped_second_nut_flush_draw_and_nut_straight_draw_flop1
        hand_ratings_flop1_draw['strong_draw']['nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1'] = self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1
        #  scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet
        hand_ratings_flop1_draw['strong_draw']['flopped_flush_and_wrap_draws_above_ten_flop1'] = self.flopped_flush_and_wrap_draws_above_ten_flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_any_set_nut_flush_draw_flop1'] = self.flopped_any_set_nut_flush_draw_flop1
        # Bot_run28_Scenario_2
        hand_ratings_flop1_draw['strong_draw']['flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop1'] = self.flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_nut_flush_draw_inside_straight_draw_flop1'] = self.flopped_nut_flush_draw_inside_straight_draw_flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_nut_wrap_on_rainbow_flop1'] = self.flopped_nut_wrap_on_rainbow_flop1
        hand_ratings_flop1_draw['strong_draw']['nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1'] = self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1

        # flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_any_wrap_non_dominated_on_rainbow_board_flop2'] = self.flopped_any_wrap_non_dominated_on_rainbow_board_flop2
        hand_ratings_flop2_draw['strong_draw']['AKQJ10_wrap_on_rainbow_flop2_board'] = self.AKQJ10_wrap_on_rainbow_flop2_board
        hand_ratings_flop2_draw['strong_draw']['AKQJ10_wrap_with_flush_draw_flop2'] = True if self.AKQJ10_wrap_flop2 and self.flopped_any_flush_draw_flop2 else False
        hand_ratings_flop2_draw['strong_draw']['flopped_nut_flush_draw_two_pair_with_top_pair_flop2'] = self.flopped_nut_flush_draw_two_pair_with_top_pair_flop2
        hand_ratings_flop2_draw['strong_draw']['top_set_on_made_straight_flop2'] = self.flopped_top_set_on_made_straight_flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_second_nut_flush_draw_and_straight_flop2'] = self.flopped_second_nut_flush_draw_and_nut_straight_draw_flop2
        hand_ratings_flop2_draw['strong_draw']['nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2'] = self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2
        # Scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet
        hand_ratings_flop2_draw['strong_draw']['flopped_flush_and_wrap_draws_above_ten_flop2'] = self.flopped_flush_and_wrap_draws_above_ten_flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_any_set_nut_flush_draw_flop2'] = self.flopped_any_set_nut_flush_draw_flop2
        # Bot_run28_Scenario_2
        hand_ratings_flop2_draw['strong_draw']['flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop2'] = self.flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_nut_flush_draw_inside_straight_draw_flop2'] = self.flopped_nut_flush_draw_inside_straight_draw_flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_nut_wrap_on_rainbow_flop2'] = self.flopped_nut_wrap_on_rainbow_flop2
        hand_ratings_flop2_draw['strong_draw']['nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2'] = self.nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2
        # MADE HAND WON'T CHANGE
        # flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_overhouse_on_flop1'] = self.flopped_overhouse_on_flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_nut_flush_flop1'] = self.flopped_nut_flush_flop1 and not self.is_board_paired_on_flop2
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_quads_flop1'] = self.flopped_quads_flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_nut_house_not_shared_flop1'] = self.flopped_nut_house_not_shared_flop1
        # flop2
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_overhouse_on_flop2'] = self.flopped_overhouse_on_flop2
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_nut_flush_flop2'] = self.flopped_nut_flush_flop2 and not self.is_board_paired_on_flop1
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_quads_flop2'] = self.flopped_quads_flop2
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_nut_house_not_shared_flop2'] = self.flopped_nut_house_not_shared_flop2
        # flop1 or flop2 straight flush
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_straight_flush_on_either_flops'] = self.flopped_straight_flush_on_either_flops
        
        # MADE HAND UNLIKELY TO CHANGE
        # flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_dry_flop1'] = self.flopped_top_set_dry_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_one_toned_flop1'] = self.flopped_top_set_one_toned_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_house_or_flush_redraw_flop1'] = self.flopped_nut_straight_with_house_or_flush_redraw_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1'] = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_house_on_flop1'] = self.flopped_nut_house_on_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_rainbow_flop1'] = self.nut_straight_with_AKQJ10_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_nut_flush_draw_top_set_flop1'] = self.flopped_nut_flush_draw_top_set_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1'] = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_on_closed_rainbow_board_flop1'] = self.nut_straight_on_closed_rainbow_board_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_nut_wrap_flop1'] = self.flopped_top_set_nut_wrap_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_any_set_nut_wrap_rainbow_flop1'] = self.flopped_any_set_nut_wrap_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_nut_flush_draw_flop1'] = self.flopped_top_set_nut_flush_draw_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_no_made_flush_straight_flop1'] = self.flopped_top_set_no_made_flush_straight_flop1
        # flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_dry_flop2'] = self.flopped_top_set_dry_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_one_toned_flop2'] = self.flopped_top_set_one_toned_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_house_or_flush_redraw_flop2'] = self.flopped_nut_straight_with_house_or_flush_redraw_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2'] = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_house_on_flop2'] = self.flopped_nut_house_on_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_rainbow_flop2'] = self.nut_straight_with_AKQJ10_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_nut_flush_draw_top_set_flop2'] = self.flopped_nut_flush_draw_top_set_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2'] = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_on_closed_rainbow_board_flop2'] = self.nut_straight_on_closed_rainbow_board_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_nut_wrap_flop2'] = self.flopped_top_set_nut_wrap_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_any_set_nut_wrap_rainbow_flop2'] = self.flopped_any_set_nut_wrap_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_nut_flush_draw_flop2'] = self.flopped_top_set_nut_flush_draw_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_no_made_flush_straight_flop2'] = self.flopped_top_set_no_made_flush_straight_flop2
        # MADE NUTS BUT LIKELY TO CHANGE
        # flop1
        hand_ratings_flop1_made['made_nuts_but_likely_to_change']['flopped_top_set_two_toned_flop1'] = self.flopped_top_set_two_toned_flop1
        hand_ratings_flop1_made['made_nuts_but_likely_to_change']['flopped_nut_straight_closed_non_rainbow_flop1_no_flush_redraw'] = self.flopped_nut_straight_closed_non_rainbow_flop1_no_flush_redraw
        hand_ratings_flop1_made['made_nuts_but_likely_to_change']['nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw'] = self.nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw
        hand_ratings_flop1_made['made_nuts_but_likely_to_change']['flopped_nut_house_on_flop1'] = self.flopped_nut_house_on_flop1
        hand_ratings_flop1_made['made_nuts_but_likely_to_change']['flopped_nut_straight_on_open_or_non_rainbow_flop1'] = self.flopped_nut_straight_on_open_or_non_rainbow_flop1

        # flop2
        hand_ratings_flop2_made['made_nuts_but_likely_to_change']['flopped_top_set_two_toned_flop2'] = self.flopped_top_set_two_toned_flop2
        hand_ratings_flop2_made['made_nuts_but_likely_to_change']['flopped_nut_straight_closed_non_rainbow_flop2_no_flush_redraw'] = self.flopped_nut_straight_closed_non_rainbow_flop2_no_flush_redraw
        hand_ratings_flop2_made['made_nuts_but_likely_to_change']['nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw'] = self.nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw
        hand_ratings_flop2_made['made_nuts_but_likely_to_change']['flopped_nut_house_on_flop2'] = self.flopped_nut_house_on_flop2
        hand_ratings_flop2_made['made_nuts_but_likely_to_change']['flopped_nut_straight_on_open_or_non_rainbow_flop2'] = self.flopped_nut_straight_on_open_or_non_rainbow_flop2
        
        
        # MADE HAND BUT POTENTIALLY DOMINATED
        # flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_house_with_overhouse_avail_flop1'] = self.flopped_house_with_overhouse_avail_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_non_top_set_nut_wrap_non_rainbow_board_flop1'] = self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_set_nothing_completed_flop1'] = self.flopped_any_set_nothing_completed_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_with_nut_flush_draw_flop1'] = self.flopped_top_two_pair_with_nut_flush_draw_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['two_pair_ace_king_no_three_bet_pre_flop1'] = self.two_pair_ace_king_no_three_bet_pre_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1'] = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop1'] = self.flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_and_flush_draw_flop1'] = self.flopped_top_two_pair_and_flush_draw_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_some_straight_draw_flop1'] = self.flopped_top_two_pair_above_ten_some_straight_draw_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['top_two_pair_with_ace_or_king_one_toned_flop1'] = self.top_two_pair_with_ace_or_king_one_toned_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_set_on_dry_flop1'] = self.flopped_any_set_on_dry_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_set_on_one_toned_flop1'] = self.flopped_any_set_on_one_toned_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_straight_flop1'] = self.flopped_some_straight_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_nut_flush_draw_any_set_flop1'] = self.flopped_nut_flush_draw_any_set_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_second_nut_flush_flop1'] = self.flopped_second_nut_flush_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop1'] = self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop1
        # bot_run47_scenario8
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_top_pair_other_flop_flop1'] = self.flopped_top_two_pair_top_pair_other_flop_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_middle_set_with_top_set_blockers_flop1'] = self.flopped_middle_set_with_top_set_blockers_flop1

        # flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_house_with_overhouse_avail_flop2'] = self.flopped_house_with_overhouse_avail_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_non_top_set_nut_wrap_non_rainbow_board_flop2'] = self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_set_nothing_completed_flop2'] = self.flopped_any_set_nothing_completed_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_with_nut_flush_draw_flop2'] = self.flopped_top_two_pair_with_nut_flush_draw_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['two_pair_ace_king_no_three_bet_pre_flop2'] = self.two_pair_ace_king_no_three_bet_pre_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2'] = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop2'] = self.flopped_top_two_pair_above_ten_nothing_complete_one_toned_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_and_flush_draw_flop2'] = self.flopped_top_two_pair_and_flush_draw_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_some_straight_draw_flop2'] = self.flopped_top_two_pair_above_ten_some_straight_draw_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['top_two_pair_with_ace_or_king_one_toned_flop2'] = self.top_two_pair_with_ace_or_king_one_toned_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_set_on_dry_flop2'] = self.flopped_any_set_on_dry_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_set_on_one_toned_flop2'] = self.flopped_any_set_on_one_toned_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_straight_flop2'] = self.flopped_some_straight_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_nut_flush_draw_any_set_flop2'] = self.flopped_nut_flush_draw_any_set_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_second_nut_flush_flop2'] = self.flopped_second_nut_flush_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop2'] = self.flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_top_pair_other_flop_flop2'] = self.flopped_top_two_pair_top_pair_other_flop_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_middle_set_with_top_set_blockers_flop2'] = self.flopped_middle_set_with_top_set_blockers_flop2

        # MONSTER DRAW
        # flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_flush_draw_any_wrap_flop1'] = self.flopped_nut_flush_draw_any_wrap_flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_flush_nut_wrap_flop1'] = self.flopped_nut_flush_nut_wrap_flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_flush_draw_and_open_ended_straight_flop1'] = self.flopped_nut_flush_draw_and_open_ended_straight_flop1
        hand_ratings_flop1_draw['monster_draw']['AKQJ10_wrap_nut_flush_draw_flop1'] = self.AKQJ10_wrap_nut_flush_draw_flop1
        # bot_run113 scenario8
        hand_ratings_flop1_draw['monster_draw']['AKQJ10_wrap_rainbow_flop_top_two_pair_flop1'] = True if self.AKQJ10_wrap_on_rainbow_flop1_board and self.flopped_top_two_pair_flop1 else False
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_flush_draw_any_set_flop1'] = self.flopped_nut_flush_draw_any_set_flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_top_set_nut_flush_draw_flop1'] = self.flopped_top_set_nut_flush_draw_flop1
        # flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_flush_draw_any_wrap_flop2'] = self.flopped_nut_flush_draw_any_wrap_flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_flush_nut_wrap_flop2'] = self.flopped_nut_flush_nut_wrap_flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_flush_draw_and_open_ended_straight_flop2'] = self.flopped_nut_flush_draw_and_open_ended_straight_flop2
        hand_ratings_flop2_draw['monster_draw']['AKQJ10_wrap_nut_flush_draw_flop2'] = self.AKQJ10_wrap_nut_flush_draw_flop2
        hand_ratings_flop2_draw['monster_draw']['AKQJ10_wrap_rainbow_flop_top_two_pair_flop2'] = True if self.AKQJ10_wrap_on_rainbow_flop2_board and self.flopped_top_two_pair_flop2 else False
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_flush_draw_any_set_flop2'] = self.flopped_nut_flush_draw_any_set_flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_top_set_nut_flush_draw_flop2'] = self.flopped_top_set_nut_flush_draw_flop2

        # summary of what I hit on turn
        hand_ratings_flop1_summary = dict()
        hand_ratings_flop2_summary = dict()
        # need to check if below loop is correct
        hand_ratings_flop1_summary['made_hand_wont_change'] = True if any([card for card in hand_ratings_flop1_made['made_hand_wont_change'].values()]) else False
        hand_ratings_flop1_summary['made_hand_unlikely_to_change'] = True if any([card for card in hand_ratings_flop1_made['made_hand_unlikely_to_change'].values()]) else False
        hand_ratings_flop1_summary['made_nuts_but_likely_to_change'] = True if any([card for card in hand_ratings_flop1_made['made_nuts_but_likely_to_change'].values()]) else False
        hand_ratings_flop1_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_flop1_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_flop1_summary['monster_draw'] = True if any([card for card in hand_ratings_flop1_draw['monster_draw'].values()]) else False
        hand_ratings_flop1_summary['weak_draw'] = True if any([card for card in hand_ratings_flop1_draw['weak_draw'].values()]) else False
        hand_ratings_flop1_summary['strong_draw'] = True if any([card for card in hand_ratings_flop1_draw['strong_draw'].values()]) else False

        hand_ratings_flop2_summary['made_hand_wont_change'] = True if any([card for card in hand_ratings_flop2_made['made_hand_wont_change'].values()]) else False
        hand_ratings_flop2_summary['made_hand_unlikely_to_change'] = True if any([card for card in hand_ratings_flop2_made['made_hand_unlikely_to_change'].values()]) else False
        hand_ratings_flop2_summary['made_nuts_but_likely_to_change'] = True if any([card for card in hand_ratings_flop2_made['made_nuts_but_likely_to_change'].values()]) else False
        hand_ratings_flop2_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_flop2_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_flop2_summary['monster_draw'] = True if any([card for card in hand_ratings_flop2_draw['monster_draw'].values()]) else False
        hand_ratings_flop2_summary['weak_draw'] = True if any([card for card in hand_ratings_flop2_draw['weak_draw'].values()]) else False
        hand_ratings_flop2_summary['strong_draw'] = True if any([card for card in hand_ratings_flop2_draw['strong_draw'].values()]) else False

        # print(f'hand_ratings_flop1_summary looks like: {hand_ratings_flop1_summary}')
        # logging.info(f'hand_ratings_flop1_summary looks like: {hand_ratings_flop1_summary}')
        # print(f'hand_ratings_flop2_summary looks like: {hand_ratings_flop2_summary}')
        # logging.info(f'hand_ratings_flop2_summary looks like: {hand_ratings_flop2_summary}')

        return (hand_ratings_flop1_made, hand_ratings_flop1_draw, hand_ratings_flop2_made,
                hand_ratings_flop2_draw, hand_ratings_flop1_summary, hand_ratings_flop2_summary)

    def paired_nums_in_my_hand(self):
        """Returns a list of the nums that are paired in my hands, e.g. [10 9 8 7 7 6] -> [7]"""
        count_of_each_nums_in_num_list = Counter(self.num_list)  # Counter(10: 2, 7: 1, 4: 1})
        return [card for card in count_of_each_nums_in_num_list if count_of_each_nums_in_num_list[card] >= 2]

    def over_pair_non_completed_flop(self):
        overpair_on_non_completed_flop1 = True if any(num > self.flop1_nums[0] for num in self.list_of_nums_pairs_in_my_hand) and self.nothing_completed_flop1 else False
        overpair_on_non_completed_flop2 = True if any(num > self.flop2_nums[0] for num in self.list_of_nums_pairs_in_my_hand) and self.nothing_completed_flop2 else False
        return overpair_on_non_completed_flop1, overpair_on_non_completed_flop2

    def flopped_pair_of_aces_one_toned_or_dry_flop(self):
        """Returns True if I have a simple pair of aces on a one-toned board (i.e. nothing completed) or dry flop."""
        flopped_pair_aces_on_one_toned_or_dry_flop1 = True if (self.dry_flop1 or self.flop1_one_toned) and self.flop1_nums[0] == 14 and 14 in self.num_list else False
        flopped_pair_aces_on_one_toned_or_dry_flop2 = True if (self.dry_flop2 or self.flop2_one_toned) and self.flop2_nums[0] == 14 and 14 in self.num_list else False
        return flopped_pair_aces_on_one_toned_or_dry_flop1, flopped_pair_aces_on_one_toned_or_dry_flop2

    def flopped_nut_flush_draw(self):
        num_suit_list = list(map(list,zip(self.num_list, self.suit_list)))
        flopped_nut_flush_draw_flop1 = True if [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1] in num_suit_list else False
        flopped_nut_flush_draw_flop2 = True if [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2] in num_suit_list else False

        flopped_second_nut_flush_draw_flop1 = True if [self.second_nut_flush_draw_nums_flop1, self.second_nut_flush_draw_suit_flop1] in num_suit_list else False
        flopped_second_nut_flush_draw_flop2 = True if [self.second_nut_flush_draw_nums_flop2, self.second_nut_flush_draw_suit_flop2] in num_suit_list else False

        # No harm in marking second nut flush draw if I have nut flush draw
        flopped_second_nut_flush_draw_flop1 = True if flopped_nut_flush_draw_flop1 else flopped_second_nut_flush_draw_flop1
        flopped_second_nut_flush_draw_flop2 = True if flopped_nut_flush_draw_flop2 else flopped_second_nut_flush_draw_flop2

        # check I have the flush draw!
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >=2:
            flopped_nut_flush_draw_flop1 = False
            flopped_second_nut_flush_draw_flop1 = False
        # check I have the flush draw!
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >=2:
            flopped_nut_flush_draw_flop2 = False
            flopped_second_nut_flush_draw_flop2 = False
        return flopped_nut_flush_draw_flop1, flopped_nut_flush_draw_flop2, flopped_second_nut_flush_draw_flop1, flopped_second_nut_flush_draw_flop2

    def flopped_what_set(self):
        """
        This function will return what set we have on the flop: top, middle, bottom, None.
        It will do this for both flops.

        Can assume that no card is paired otherwise it is already considered in the 'houses' - so no worries here.

        Adding a bit later on - if I have middle set with a top set blocker in my hand.
        I will rate my hand as top set. If someone has top set then it's just a cooler.
        """
        flopped_what_set_flop1 = None
        flopped_what_set_flop2 = None
        num_of_set_flopped_flop1 = None
        num_of_set_flopped_flop2 = None
        if self.num_list.count(self.flop1_nums[0]) >= 2:
            flopped_what_set_flop1 = 'top'
        # TODO: REMINDER; removed rating top set if I have middle set and there are some blockers,
        #  because it can get me into real trouble if and when someone really has top set
        #  e.g. old_bot_run6_1_flop_scenario10; created a new attribute flopped_middle_set_with_top_set_blocked

            num_of_set_flopped_flop1 = self.flop1_nums[1]
        elif self.num_list.count(self.flop1_nums[1]) >= 2:
            flopped_what_set_flop1 = 'middle'
            if self.num_list.count(self.flop1_nums[0]) + self.flop2_nums.count(self.flop1_nums[0]) >= 2:
                flopped_what_set_flop1 = 'top'
            num_of_set_flopped_flop1 = self.flop1_nums[1]
        elif self.num_list.count(self.flop1_nums[2]) >= 2:
            flopped_what_set_flop1 = 'bottom'
            num_of_set_flopped_flop1 = self.flop1_nums[2]
        if self.num_list.count(self.flop2_nums[0]) >= 2:
            flopped_what_set_flop2 = 'top'
            num_of_set_flopped_flop2 = self.flop2_nums[0]
        elif self.num_list.count(self.flop2_nums[1]) >= 2:
            flopped_what_set_flop2 = 'middle'
            if self.num_list.count(self.flop2_nums[0]) + self.flop1_nums.count(self.flop2_nums[0]) >= 2:
                flopped_what_set_flop2 = 'top'
            num_of_set_flopped_flop2 = self.flop2_nums[1]
        elif self.num_list.count(self.flop2_nums[2]) >= 2:
            flopped_what_set_flop2 = 'bottom'
            num_of_set_flopped_flop2 = self.flop2_nums[2]

        # Special case - if I have AKK in my hand and on the flop there is AKx
        # I will consider this top set
        if 14 in self.flop1_nums and 13 in self.flop1_nums:
            if 14 in self.num_list and self.num_list.count(13) >= 2:
                flopped_what_set_flop1 = 'top'
        if 14 in self.flop2_nums and 13 in self.flop2_nums:
            if 14 in self.num_list and self.num_list.count(13) >= 2:
                flopped_what_set_flop2 = 'top'

        # Nullify if board is paired
        if self.is_board_paired_on_flop1:
            flopped_what_set_flop1 = None
        if self.is_board_paired_on_flop2:
            flopped_what_set_flop2 = None

        return (flopped_what_set_flop1, flopped_what_set_flop2,
                num_of_set_flopped_flop1, num_of_set_flopped_flop2)

    def flopped_middle_set_with_top_set_blockers(self):
        """Returns true if I flopped middle set, and there is a blocker in my hand
        or on other flop of the top card, i.e. makes it less likely someone has top set."""
        flopped_middle_set_with_top_set_blocked_flop1 = True if self.flopped_what_set_flop1 == 'middle' and (self.flop1_nums[0] in self.num_list or self.flop1_nums[0] in self.flop2_nums) else False
        flopped_middle_set_with_top_set_blocked_flop2 = True if self.flopped_what_set_flop2 == 'middle' and (self.flop2_nums[0] in self.num_list or self.flop2_nums[0] in self.flop1_nums) else False
        return flopped_middle_set_with_top_set_blocked_flop1, flopped_middle_set_with_top_set_blocked_flop2

    def over_house_check(self):
        """
        e.g. I have 10 10 on a 10 4 4 board.
        """
        overhouse_flop1 = False
        overhouse_flop2 = False

        if self.high_or_low_paired_board_flop1 == 'low':
            if self.num_list.count(self.flop1_nums[0]) >= 2:
                overhouse_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'low':
            if self.num_list.count(self.flop2_nums[0]) >= 2:
                overhouse_flop2 = True
        return overhouse_flop1, overhouse_flop2

    def check_nut_house_on_flop(self):
        """
        This function will return if we have the nut house.
        This is only possible if we have a 'top paired board', e.g. 10 10 4
        """
        flopped_nut_house_on_flop1 = False
        flopped_nut_house_on_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'high':
            if self.flop1_nums[1] in self.num_list and self.flop1_nums[2] in self.num_list:
                flopped_nut_house_on_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high':
            if self.flop2_nums[1] in self.num_list and self.flop2_nums[2] in self.num_list:
                flopped_nut_house_on_flop2 = True
        return flopped_nut_house_on_flop1, flopped_nut_house_on_flop2

    def flopped_locked_house(self):
        """
        # nut house LOCKED - where paired card is 10 or higher, and non-paired card is 9 or higher
        """
        flopped_locked_nut_house_flop1 = True if self.is_board_paired_on_flop1 and self.flopped_nut_house_on_flop1 and self.flop1_nums[0] >= 10 and self.flop1_nums[2] >= 9 else False
        flopped_locked_nut_house_flop2 = True if self.is_board_paired_on_flop2 and self.flopped_nut_house_on_flop2 and self.flop2_nums[0] >= 10 and self.flop2_nums[2] >= 9 else False
        return flopped_locked_nut_house_flop1, flopped_locked_nut_house_flop2

    def flopped_locked_nut_house_with_overhouse_avail(self):
        flopped_locked_nut_house_with_overhouse_flop1 = True if self.flopped_house_with_overhouse_avail_flop1 and self.flop1_nums[0] >= 12 else False
        flopped_locked_nut_house_with_overhouse_flop2 = True if self.flopped_house_with_overhouse_avail_flop2 and self.flop2_nums[0] >= 12 else False
        return flopped_locked_nut_house_with_overhouse_flop1, flopped_locked_nut_house_with_overhouse_flop2

    def flopped_locked_house_bcp_above_queen(self):
        flopped_locked_house_bcp_above_queen_flop1 = True if self.high_or_low_paired_board_flop1=='low' and self.flop1_nums[0] >= 11 and self.flopped_house_with_overhouse_avail_flop1 else False
        flopped_locked_house_bcp_above_queen_flop2 = True if self.high_or_low_paired_board_flop2=='low' and self.flop2_nums[0] >= 11 and self.flopped_house_with_overhouse_avail_flop2 else False
        return flopped_locked_house_bcp_above_queen_flop1, flopped_locked_house_bcp_above_queen_flop2

    def nut_flush_draw_any_set(self):
        flopped_nut_flush_draw_top_set_flop1 = True if self.flopped_nut_flush_draw_flop1 and self.flopped_what_set_flop1 == 'top' else False
        flopped_nut_flush_draw_top_set_flop2 = True if self.flopped_nut_flush_draw_flop2 and self.flopped_what_set_flop2 == 'top' else False
        flopped_nut_flush_draw_any_set_flop1 = True if self.flopped_nut_flush_draw_flop1 and self.flopped_what_set_flop1 else False
        flopped_nut_flush_draw_any_set_flop2 = True if self.flopped_nut_flush_draw_flop2 and self.flopped_what_set_flop2 else False
        return flopped_nut_flush_draw_top_set_flop1, flopped_nut_flush_draw_top_set_flop2, flopped_nut_flush_draw_any_set_flop1, flopped_nut_flush_draw_any_set_flop2

    def nut_straight_with_AKQJ10_non_rainbow_house_redraw(self):
        nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1 = True if self.nut_straight_with_AKQJ10_non_rainbow_flop1 and self.flopped_what_set_flop1 else False
        nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2 = True if self.nut_straight_with_AKQJ10_non_rainbow_flop2 and self.flopped_what_set_flop2 else False
        return nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1, nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2

    def flopped_under_house(self):
        """
        This function will return if we flopped an underhouse on either flops.
        And underhouse is if board is 10 10 4 and I have 4 4 in my hand.
        """
        flopped_underhouse_flop1 = True if self.high_or_low_paired_board_flop1 == 'high' and \
            self.num_list.count(self.flop1_nums[2]) >= 2 else False
        flopped_underhouse_flop2 = True if self.high_or_low_paired_board_flop2 == 'high' and \
            self.num_list.count(self.flop2_nums[2]) >= 2 else False
        return flopped_underhouse_flop1, flopped_underhouse_flop2

    def flopped_any_set_nothing_completed_flop(self):
        flopped_any_set_flop1_nothing_completed = False
        flopped_any_set_flop2_nothing_completed = False
        if self.flopped_what_set_flop1 and self.nothing_completed_flop1:
                flopped_any_set_flop1_nothing_completed = True
        if self.flopped_what_set_flop2 and self.nothing_completed_flop2:
                flopped_any_set_flop2_nothing_completed = True
        return flopped_any_set_flop1_nothing_completed, flopped_any_set_flop2_nothing_completed

    def flopped_middle_set_top_card_on_both_flops(self):
        """If I have middle set and top num on both flops"""
        flopped_middle_set_top_card_on_both_flop1 = False
        flopped_middle_set_top_card_on_both_flop2 = False
        if self.flopped_what_set_flop1 == 'middle':
            if self.flop1_nums[0] in self.flop2_nums:
                flopped_middle_set_top_card_on_both_flop1 = True
        if self.flopped_what_set_flop2 == 'middle':
            if self.flop2_nums[0] in self.flop1_nums:
                flopped_middle_set_top_card_on_both_flop2 = True
        return flopped_middle_set_top_card_on_both_flop1, flopped_middle_set_top_card_on_both_flop2


    def flopped_top_two_pair_with_nut_flush_draw(self):
        flopped_top_two_pair_with_nut_flush_draw_flop1 = False
        flopped_top_two_pair_with_nut_flush_draw_flop2 = False
        if self.flopped_top_two_pair_on_straight_completed_flop1 and self.flopped_nut_flush_draw_flop1:
            flopped_top_two_pair_with_nut_flush_draw_flop1 = True
        if self.flopped_top_two_pair_on_straight_completed_flop2 and self.flopped_nut_flush_draw_flop2:
            flopped_top_two_pair_with_nut_flush_draw_flop2 = True
        return flopped_top_two_pair_with_nut_flush_draw_flop1, flopped_top_two_pair_with_nut_flush_draw_flop2

    def two_pair_ace_king_no_three_bet_pre_flop(self, extra_information):
        one_pair_ace_and_king_flop1_no_three_bet_pre_flop = False
        one_pair_ace_and_king_flop2_no_three_bet_pre_flop = False
        if not extra_information.get('opp_three_bet_pre_flop'):
            if 14 in self.num_list and 13 in self.num_list:
                if 14 in self.flop1_nums and 13 in self.flop1_nums:
                    one_pair_ace_and_king_flop1_no_three_bet_pre_flop = True
            if 14 in self.num_list and 13 in self.num_list:
                if 14 in self.flop2_nums and 13 in self.flop2_nums:
                    one_pair_ace_and_king_flop2_no_three_bet_pre_flop = True
        return one_pair_ace_and_king_flop1_no_three_bet_pre_flop, one_pair_ace_and_king_flop2_no_three_bet_pre_flop

    def flopped_top_pair_with_4_overcards_do_not_complete_straight(self):
        """
        This is a special case where I have top pair in my hand, and there is a straight draw with
        the other two lower cards, e.g. Q 3 2, and I have 4 or more overcards to the 3 2 that DO NOT complete
        the straight, and let's say DO NOT create more straights**
        So let's say that last bit that the difference is more than 3 spaces away.
        """
        flopped_top_pair_with_4_overcards_do_not_complete_straight_flop1 = False
        flopped_top_pair_with_4_overcards_do_not_complete_straight_flop2 = False
        if self.flop1_nums[0] - self.flop1_nums[1] >= 5 and self.flop1_nums[0] in self.num_list:
            if len([num for num in self.num_list if num > self.flop1_nums[1] + 3]) >= 4:
                flopped_top_pair_with_4_overcards_do_not_complete_straight_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] >= 5 and self.flop2_nums[0] in self.num_list:
            if len([num for num in self.num_list if num > self.flop2_nums[1] + 3]) >= 4:
                flopped_top_pair_with_4_overcards_do_not_complete_straight_flop2 = True
        return flopped_top_pair_with_4_overcards_do_not_complete_straight_flop1, flopped_top_pair_with_4_overcards_do_not_complete_straight_flop2


    def flopped_house_with_overhouse_avail(self):
        """
        e.g. flop: 10 4 4 and I have a 10 and a 4 in my hand.
        """
        flopped_house_with_overhouse_avail_flop1 = True if self.high_or_low_paired_board_flop1 == 'low' and \
            all(card in self.num_list for card in (self.flop1_nums[0], self.flop1_nums[1])) else False
        flopped_house_with_overhouse_avail_flop2 = True if self.high_or_low_paired_board_flop2 == 'low' and \
            all(card in self.num_list for card in (self.flop2_nums[0], self.flop2_nums[1])) else False
        return flopped_house_with_overhouse_avail_flop1, flopped_house_with_overhouse_avail_flop2

    def flopped_nut_house_lower_card_paired(self):
        """This is possible if the non_paired higher card is on the other flop."""
        flop1_nut_house_lower_card_paired = True if self.flopped_house_with_overhouse_avail_flop1 and self.flop1_nums[0] in self.flop2_nums else False
        flop2_nut_house_lower_card_paired = True if self.flopped_house_with_overhouse_avail_flop2 and self.flop2_nums[0] in self.flop1_nums else False
        return flop1_nut_house_lower_card_paired, flop2_nut_house_lower_card_paired

    def set_on_made_straight_flop(self):
        flopped_top_set_on_made_straight_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.is_straight_completed_on_flop1 else False
        flopped_top_set_on_made_straight_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.is_straight_completed_on_flop2 else False
        flopped_any_set_on_made_straight_flop1 = True if self.flopped_what_set_flop1 and self.is_straight_completed_on_flop1 else False
        flopped_any_set_on_made_straight_flop2 = True if self.flopped_what_set_flop2 and self.is_straight_completed_on_flop2 else False
        return (flopped_top_set_on_made_straight_flop1, flopped_top_set_on_made_straight_flop2,
                flopped_any_set_on_made_straight_flop1, flopped_any_set_on_made_straight_flop2)

    def set_on_made_flush_flop(self):
        flopped_top_set_on_made_flush_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.is_flush_completed_on_flop1 else False
        flopped_top_set_on_made_flush_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.is_flush_completed_on_flop2 else False
        flopped_any_set_on_made_flush_flop1 = True if self.flopped_what_set_flop1 and self.is_flush_completed_on_flop1 else False
        flopped_any_set_on_made_flush_flop2 = True if self.flopped_what_set_flop2 and self.is_flush_completed_on_flop2 else False
        return (flopped_top_set_on_made_flush_flop1, flopped_any_set_on_made_flush_flop1,
                flopped_top_set_on_made_flush_flop2, flopped_any_set_on_made_flush_flop2)

    def flopped_any_flush_inside_straight_flop(self):
        flopped_any_flush_with_inside_straight_draw_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flopped_any_flush_draw_flop1 else False
        flopped_any_flush_with_inside_straight_draw_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flopped_any_flush_draw_flop2 else False
        return flopped_any_flush_with_inside_straight_draw_flop1, flopped_any_flush_with_inside_straight_draw_flop2

    def flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop(self):
        flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.flopped_backdoor_wrap_on_flop1 else False
        flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.flopped_backdoor_wrap_on_flop2 else False
        return flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop1, flopped_second_nut_flush_draw_one_toned_flush_backdoor_wrap_flop2

    def flopped_nut_straight_on_open_or_non_rainbow_flop(self):
        """Returns True if I flopped the nut straight on EITHER an open straight & rainbow board OR closed non-rainbow or rainbow board.
        BUT NOT both open and non-rainbow."""
        flopped_nut_straight_on_open_or_non_rainbow_flop1 = False
        flopped_nut_straight_on_open_or_non_rainbow_flop2 = False
        if self.flopped_nut_straight_flop1:
            if (self.open_or_closed_straight_flop1=='C') or (self.open_or_closed_straight_flop1=='O' and not self.is_flush_draw_on_flop1):
                flopped_nut_straight_on_open_or_non_rainbow_flop1 = True
        if self.flopped_nut_straight_flop2:
            if (self.open_or_closed_straight_flop2 == 'C') or (self.open_or_closed_straight_flop1 == 'O' and not self.is_flush_draw_on_flop2):
                flopped_nut_straight_on_open_or_non_rainbow_flop2 = True
        return flopped_nut_straight_on_open_or_non_rainbow_flop1, flopped_nut_straight_on_open_or_non_rainbow_flop2

    def nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop(self):
        """Returns True if I have the nut flush draw with top two pairs above 10.
        Or top two pairs with an ace, e.g. A 8."""
        flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1 = False
        flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2 = False
        if self.flopped_nut_flush_draw_flop1 and (self.flopped_top_two_pair_above_ten_flop1 or self.top_two_pair_with_ace_or_king_one_toned_flop1):
            flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1 = True
        if self.flopped_nut_flush_draw_flop1 and (self.flopped_top_two_pair_above_ten_flop2 or self.top_two_pair_with_ace_or_king_one_toned_flop2):
            flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2 = True
        return flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop1, flopped_nut_flush_draw_top_two_higher_than_ten_or_top_two_with_ace_flop2

    def flopped_nut_wrap_on_flop(self):
        """
        Returns if I flopped;
        flopped_nut_wrap_on_flop_flop
        flopped_nut_wrap_on_non_rainbow_board_flop
        flopped_any_wrap_on_rainbow_board_flop
        """
        flopped_nut_wrap_on_rainbow_flop1 = False
        flopped_nut_wrap_on_rainbow_flop2 = False
        flopped_nut_wrap_on_any_flop1 = False
        flopped_nut_wrap_on_any_flop2 = False
        flopped_any_wrap_on_rainbow_flop1 = False
        flopped_any_wrap_on_rainbow_flop2 = False

        if self.three_card_wrap_combis_on_flop1:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                if self.is_flop1_rainbow:
                    flopped_nut_wrap_on_rainbow_flop1 = True
                flopped_nut_wrap_on_any_flop1 = True
            elif len(self.three_card_wrap_combis_on_flop1) >= 2:
                if any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1):
                    flopped_any_wrap_on_rainbow_flop2 = True if self.is_flop1_rainbow else False
        if self.three_card_wrap_combis_on_flop2:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]):
                if self.is_flop2_rainbow:
                    flopped_nut_wrap_on_rainbow_flop2 = True
                flopped_nut_wrap_on_any_flop2 = True
            elif len(self.three_card_wrap_combis_on_flop2) >= 2:
                if any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2):
                    flopped_any_wrap_on_rainbow_flop2 = True if self.is_flop2_rainbow else False

        # Special case; see new_bot_run4 scenario2; If I have second nut wrap and the first two nums are 4 away from each other
        # mark it as though I have nut wrap
        # e.g. A 10 7 on the flop and I have J 9 8; I would play in real life like I had the nut wrap or treat it so
        if len(self.three_card_wrap_combis_on_flop1) >= 2 and not flopped_nut_wrap_on_any_flop1:
            flopped_nut_wrap_on_any_flop1 = True if all(num in self.num_list for num in self.three_card_wrap_combis_on_flop1[1]) and self.flop1_nums[0]-self.flop1_nums[1] == 4 else False
        if len(self.three_card_wrap_combis_on_flop2) >= 2 and not flopped_nut_wrap_on_any_flop2:
            flopped_nut_wrap_on_any_flop2 = True if all(num in self.num_list for num in self.three_card_wrap_combis_on_flop2[1]) and self.flop2_nums[0]-self.flop2_nums[1] == 4 else False

        # Special case #2  A Q 4 ; the nut wrap with A and any other low card in 2 3 4 5
        # Note where I have and self.flop1_nums[1] - self.flop1_nums[2] >= 4; it is the second and third card, that is correct- think about it
        if not self.is_straight_completed_on_flop1:
            if 14 in self.flop1_nums and any(num in self.flop1_nums for num in [2,3,4,5]) and self.flop1_nums[1] - self.flop1_nums[2] >= 4:
                flopped_nut_wrap_on_any_flop1 = True if all(num in self.num_list for num in [2,3,4,5] if num not in self.flop1_nums) else flopped_nut_wrap_on_any_flop1
                flopped_nut_wrap_on_rainbow_flop1 = True if flopped_nut_wrap_on_any_flop1 and self.is_flop1_rainbow else False
        if not self.is_straight_completed_on_flop2:
            if 14 in self.flop2_nums and any(num in self.flop2_nums for num in [2,3,4,5]) and self.flop2_nums[1] - self.flop2_nums[2] >= 4:
                flopped_nut_wrap_on_any_flop2 = True if all(num in self.num_list for num in [2,3,4,5] if num not in self.flop2_nums) else flopped_nut_wrap_on_any_flop2
                flopped_nut_wrap_on_rainbow_flop2 = True if flopped_nut_wrap_on_any_flop2 and self.is_flop2_rainbow else False

        return flopped_nut_wrap_on_rainbow_flop1, flopped_nut_wrap_on_rainbow_flop2, \
               flopped_nut_wrap_on_any_flop1, flopped_nut_wrap_on_any_flop2, \
               flopped_any_wrap_on_rainbow_flop1, flopped_any_wrap_on_rainbow_flop2

    def flopped_second_nut_wrap_on_any_flop(self):
        flopped_second_nut_wrap_on_any_flop1 = False
        flopped_second_nut_wrap_on_any_flop2 = False
        if len(self.three_card_wrap_combis_on_flop1) >= 2:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[1]):
                flopped_second_nut_wrap_on_any_flop1 = True
        if len(self.three_card_wrap_combis_on_flop2) >= 2:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[1]):
                flopped_second_nut_wrap_on_any_flop2 = True
        return flopped_second_nut_wrap_on_any_flop1, flopped_second_nut_wrap_on_any_flop2

    def flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop_num(self):
        """
        e.g. J 8 6 and I have 10 9 8 7
        """
        flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop1 = False
        flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop2 = False
        if self.flopped_second_nut_wrap_flop1 and self.flop1_nums[0] - self.flop1_nums[1] == 3 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop1 = True
        if self.flopped_second_nut_wrap_flop2 and self.flop2_nums[0] - self.flop2_nums[1] == 3 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop2 = True
        return flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop1, flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop2

    def quads_checker(self):
        flopped_quads_flop1 = False
        flopped_quads_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'low':
            if self.num_list.count(self.flop1_nums[1]) >= 2:
                flopped_quads_flop1 = True
        elif self.high_or_low_paired_board_flop1 == 'high':
            if self.num_list.count(self.flop1_nums[1]) >= 2:
                flopped_quads_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'low':
            if self.num_list.count(self.flop2_nums[1]) >= 2:
                flopped_quads_flop2 = True
        elif self.high_or_low_paired_board_flop2 == 'high':
            if self.num_list.count(self.flop2_nums[1]) >= 2:
                flopped_quads_flop2 = True

        # if three of the same cards/nums are on the flop!
        if len(set(self.flop1_nums)) == 1 and self.flop1_nums[0] in self.num_list:
            flopped_quads_flop1 = True
        if len(set(self.flop2_nums)) == 1 and self.flop2_nums[0] in self.num_list:
            flopped_quads_flop2 = True

        return flopped_quads_flop1, flopped_quads_flop2
    
    def flopped_any_wrap_non_dominated_on_rainbow_board(self):
        """
        This came from bot_run25 on flop, scenario3. 
        If you look at flop1 - it is dominated, my 10 8 7 is very weak, 
        because any 12 or 10 completes the higher straight. 
        
        And I was rating non-nut wrap on rainbow as strong_draw, which 
        it should be, BUT NOT if it is dominated like this. 
        i.e. if the first and second card make another wrap, then
        the second and third card's wrap are DOMINATED.

        Here are the conditions for non-dominated wrap:
        1) If I have nut wrap I'll mark it as True that I have non-dominated wrap.
        2) Otherwise, if I have any wrap with first two cards on flop, then yes again.
        3) But if I have wrap with second and third card on flop, then I need to check that
        the first two cards don't make a wrap (difference between them needs to be >= 5);
        and if they do them mark my wrap as dominated.

        I initially had the distance between the first two cards as >=5, but changed it to 4, after looking at
        bot_run47_scenario7, on flop1
        """
        flopped_any_wrap_non_dominated_on_rainbow_flop1 = False
        flopped_any_wrap_non_dominated_on_rainbow_flop2 = False
        flop1_wrap_combi_first_two_cards, flop1_wrap_combi_sec_two_cards = [], []
        flop2_wrap_combi_first_two_cards, flop2_wrap_combi_sec_two_cards = [], []
        for combi in self.three_card_wrap_combis_on_flop1:
            distance_to_first_combi = sum(abs(num-self.flop1_nums[0]) for num in combi)
            distance_to_second_combi = sum(abs(num - self.flop1_nums[2]) for num in combi)
            if distance_to_first_combi < distance_to_second_combi:
                flop1_wrap_combi_first_two_cards.append(combi)
            else:
                flop1_wrap_combi_sec_two_cards.append(combi)
        if self.flopped_nut_wrap_on_rainbow_flop1:
            flopped_any_wrap_non_dominated_on_rainbow_flop1 = True
        else:
            for combi in flop1_wrap_combi_first_two_cards:
                if all(card in self.num_list for card in combi):
                    flopped_any_wrap_non_dominated_on_rainbow_flop1 = True
                    break
            if flop1_wrap_combi_sec_two_cards:
                if self.flop1_nums[0] - self.flop1_nums[1] >= 4:
                    for combi in flop1_wrap_combi_sec_two_cards:
                        if all(card in self.num_list for card in combi):
                            flopped_any_wrap_non_dominated_on_rainbow_flop1 = True
                            break
        # flop2
        for combi in self.three_card_wrap_combis_on_flop2:
            distance_to_first_combi = sum(abs(num-self.flop2_nums[0]) for num in combi)
            distance_to_second_combi = sum(abs(num - self.flop2_nums[2]) for num in combi)
            if distance_to_first_combi < distance_to_second_combi:
                flop2_wrap_combi_first_two_cards.append(combi)
            else:
                flop2_wrap_combi_sec_two_cards.append(combi)
        if self.flopped_nut_wrap_on_rainbow_flop2:
            flopped_any_wrap_non_dominated_on_rainbow_flop2 = True
        else:
            for combi in flop2_wrap_combi_first_two_cards:
                if all(card in self.num_list for card in combi):
                    flopped_any_wrap_non_dominated_on_rainbow_flop2 = True
                    break
            if flop2_wrap_combi_sec_two_cards:
                if self.flop2_nums[0] - self.flop2_nums[1] >= 4:
                    for combi in flop2_wrap_combi_sec_two_cards:
                        if all(card in self.num_list for card in combi):
                            flopped_any_wrap_non_dominated_on_rainbow_flop2 = True
                            break
        flopped_any_wrap_non_dominated_on_rainbow_flop1 = False if not self.is_flop1_rainbow else flopped_any_wrap_non_dominated_on_rainbow_flop1
        flopped_any_wrap_non_dominated_on_rainbow_flop2 = False if not self.is_flop2_rainbow else flopped_any_wrap_non_dominated_on_rainbow_flop2
        return flopped_any_wrap_non_dominated_on_rainbow_flop1, flopped_any_wrap_non_dominated_on_rainbow_flop2

    def nut_flush_draw_both_flops(self):
        """
        Returns True if I have the nut flush draw on both boards and neither board is paired.
        N.B. The nut flush suit must be the same on both boards.

        I will nullify at the end of the function to make sure no board is paired.
        """
        same_nut_flush_draw_on_both_boards_in_my_hand = False
        same_second_nut_flush_draw_on_both_boards_in_my_hand = False
        if [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1] == [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2]:
            for num,suit in zip(self.num_list, self.suit_list):
                if [num, suit] == [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1]:  # check nut flush card is in my hand
                    if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:  # check I do have the flush draw
                        same_nut_flush_draw_on_both_boards_in_my_hand = True

        if [self.second_nut_flush_draw_nums_flop1, self.second_nut_flush_draw_suit_flop1] == [self.second_nut_flush_draw_nums_flop2, self.second_nut_flush_draw_suit_flop2]:
            for num,suit in zip(self.num_list, self.suit_list):
                if [num, suit] == [self.second_nut_flush_draw_nums_flop1, self.second_nut_flush_draw_suit_flop1]:  # check nut flush card is in my hand
                    if self.suit_list.count(self.second_nut_flush_draw_suit_flop1) >= 2:  # check I do have the flush draw
                        same_second_nut_flush_draw_on_both_boards_in_my_hand = True

        # Nullify if either boards are paired
        if self.is_board_paired_on_flop1 or self.is_board_paired_on_flop2:
            same_nut_flush_draw_on_both_boards_in_my_hand = False
            same_second_nut_flush_draw_on_both_boards_in_my_hand = False

        return same_nut_flush_draw_on_both_boards_in_my_hand, same_second_nut_flush_draw_on_both_boards_in_my_hand

    def seven_flush_draw_or_made_suit_account_for_flop(self):
        seven_flush_draw_suit_account_for_flop1 = False
        seven_flush_draw_suit_account_for_flop2 = False
        seven_flush_completed_suit_account_for_flop1 = False
        seven_flush_completed_suit_account_for_flop2 = False

        if self.nut_flush_draw_suit_on_flop1:
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) + self.flop1_suits.count(self.nut_flush_draw_suit_on_flop1) + self.flop2_suits.count(self.nut_flush_draw_suit_on_flop1) >= 7:
                seven_flush_draw_suit_account_for_flop1 = True
        if self.nut_flush_draw_suit_on_flop2:
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop2) + self.flop1_suits.count(self.nut_flush_draw_suit_on_flop2) + self.flop2_suits.count(self.nut_flush_draw_suit_on_flop2) >= 7:
                seven_flush_draw_suit_account_for_flop2 = True
        if self.nut_flush_suit_flop1:
            if self.suit_list.count(self.nut_flush_suit_flop1) + self.flop1_suits.count(self.nut_flush_suit_flop1) + self.flop2_suits.count(self.nut_flush_suit_flop1) >= 7:
                seven_flush_completed_suit_account_for_flop1 = True
        if self.nut_flush_suit_flop2:
            if self.suit_list.count(self.nut_flush_suit_flop2) + self.flop1_suits.count(self.nut_flush_suit_flop2) + self.flop2_suits.count(self.nut_flush_suit_flop2) >= 7:
                seven_flush_completed_suit_account_for_flop2 = True
        return seven_flush_draw_suit_account_for_flop1, seven_flush_draw_suit_account_for_flop2, seven_flush_completed_suit_account_for_flop1, seven_flush_completed_suit_account_for_flop2

    def straight_flush(self):
        """
        Returns True if I flopped straight flush on either flop1 or flop2.
        two_card_straight_flush_combis looks like: [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        """
        num_suit_list_combined = list(map(list, zip(self.num_list, self.suit_list)))
        for two_card_combi in self.two_card_straight_flush_on_flop_combis:  # [[8, 'C'], [7, 'C']]
            if all(combi in num_suit_list_combined for combi in two_card_combi):
                return True
        return False

    def nut_house_not_shared(self):
        """Returns True if I have the nut house, and the paired card is also on the other flop,
        eg. 10 10 7 is on one flop and i have 10 7 in my hand, and the other 10 is on other flop"""
        flopped_nut_house_not_shared_flop1 = False
        flopped_nut_house_not_shared_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'high' and self.flopped_nut_house_on_flop1:
            if self.flop1_nums[0] in self.flop2_nums:
                flopped_nut_house_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high' and self.flopped_nut_house_on_flop2:
            if self.flop2_nums[0] in self.flop1_nums:
                flopped_nut_house_not_shared_flop2 = True
        return flopped_nut_house_not_shared_flop1, flopped_nut_house_not_shared_flop2

    def trips_tcp_not_shared_flop(self):
        """Returns True if I have top card paired trips that is non-shared as the other trips card
        is on the other flop.
        e.g. 10 10 7 is on one flop and I have 10 in my hand, and the other 10 is on other flop
        BUT I DO NOT HAVE THE 7."""
        trips_tcp_not_shared_flop1 = False
        trips_tcp_not_shared_flop2 = False
        
        if self.high_or_low_paired_board_flop1 == 'high' and self.flopped_trips_flop1 and not self.flopped_nut_house_on_flop1:
            # NOT having the nut house, implies I have trips only**
            if self.flop1_nums[0] in self.flop2_nums and self.flop1_nums[0] in self.num_list:
                trips_tcp_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high' and self.flopped_trips_flop2 and not self.flopped_nut_house_on_flop2:
            if self.flop2_nums[0] in self.flop1_nums and self.flop2_nums[0] in self.num_list:
                trips_tcp_not_shared_flop2 = True
        return trips_tcp_not_shared_flop1, trips_tcp_not_shared_flop2

    def trips_bcp_not_shared_flop(self):
        """Returns True if I have bottom card paired trips that is non-shared as the other trips card
        is on the other flop.
        e.g. 10 7 7 is on one flop and I have 7 in my hand, and the other 7 is on other flop
        BUT I DO NOT HAVE THE 10."""
        trips_tcp_not_shared_flop1 = False
        trips_tcp_not_shared_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'low' and self.flopped_trips_flop1 and not self.flopped_nut_house_on_flop1:
            # NOT having the nut house, implies I have trips only**
            if self.flop1_nums[2] in self.flop2_nums:
                trips_tcp_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'low' and self.flopped_trips_flop2 and not self.flopped_nut_house_on_flop2:
            if self.flop2_nums[2] in self.flop1_nums:
                trips_tcp_not_shared_flop2 = True
        return trips_tcp_not_shared_flop1, trips_tcp_not_shared_flop2

    def house_bcp_not_shared_flop(self):
        house_bcp_not_shared_flop1 = False
        house_bcp_not_shared_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'low' and self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list:
            if self.flop1_nums[1] in self.flop2_nums:
                house_bcp_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'low' and self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list:
            if self.flop2_nums[1] in self.flop1_nums:
                house_bcp_not_shared_flop2 = True
        return house_bcp_not_shared_flop1, house_bcp_not_shared_flop2

    def trips_bcp(self):
        """Simply returns if I have trips with bottom card paired."""
        flopped_trips_bcp_flop1 = True if self.high_or_low_paired_board_flop1 == 'low' and self.flop1_nums[2] in self.num_list else False
        flopped_trips_bcp_flop2 = True if self.high_or_low_paired_board_flop2 == 'low' and self.flop2_nums[2] in self.num_list else False
        return flopped_trips_bcp_flop1, flopped_trips_bcp_flop2

    def trips_checker(self):
        """
        Checks if I have:
        - trips where top card is paired and three or more overcards in my hand
        - trips where top card is paired and less than three overcards in my hand
        - trips where non-top card is paired
        """
        top_card_paired_trips_three_more_overcards_flop1 = False
        top_card_paired_trips_three_more_overcards_flop2 = False
        top_card_paired_trips_less_than_three_overcards_flop1 = False
        top_card_paired_trips_less_than_three_overcards_flop2 = False
        non_top_card_paired_trips_three_more_overcards_flop1 = False
        non_top_card_paired_trips_three_more_overcards_flop2 = False
        non_top_card_paired_trips_less_than_three_overcards_flop1 = False
        non_top_card_paired_trips_less_than_three_overcards_flop2 = False

        num_list_set = set(self.num_list)

        # Check if I have trips on a 'high' paired board
        if self.high_or_low_paired_board_flop1 == 'high':
            overcards_flop1_count = 0
            top_card_paired_trips_flop1 = True if self.flop1_nums[0] in self.num_list else False
            for card in num_list_set:
                if card > self.flop1_nums[2]:
                    overcards_flop1_count += 1

            top_card_paired_trips_three_more_overcards_flop1 = True if overcards_flop1_count >=3 and top_card_paired_trips_flop1 else False
            top_card_paired_trips_less_than_three_overcards_flop1 = True if overcards_flop1_count < 3 and top_card_paired_trips_flop1 else False
        if self.high_or_low_paired_board_flop2 == 'high':
            overcards_flop2_count = 0
            top_card_paired_trips_flop2 = True if self.flop2_nums[0] in self.num_list else False
            for card in num_list_set:
                if card > self.flop2_nums[2]:
                    overcards_flop2_count += 1
            top_card_paired_trips_three_more_overcards_flop2 = True if overcards_flop2_count >= 3 and top_card_paired_trips_flop2 else False
            top_card_paired_trips_less_than_three_overcards_flop2 = True if overcards_flop2_count < 3 and top_card_paired_trips_flop2 else False
        # Check if I have trips on a 'low' paired board
        if self.high_or_low_paired_board_flop1 == 'low':
            overcards_to_non_top_card_paired_flop1 = 0
            for card in num_list_set:
                if card > self.flop1_nums[0]:
                    overcards_to_non_top_card_paired_flop1 += 1
            non_top_card_paired_trips_flop1 = True if self.flop1_nums[1] in self.num_list else False
            non_top_card_paired_trips_three_more_overcards_flop1 = True if overcards_to_non_top_card_paired_flop1 >= 3 and non_top_card_paired_trips_flop1 else False
            non_top_card_paired_trips_less_than_three_overcards_flop1 = True if overcards_to_non_top_card_paired_flop1 < 3 and non_top_card_paired_trips_flop1 else False
        if self.high_or_low_paired_board_flop2 == 'low':
            overcards_to_non_top_card_paired_flop2 = 0
            for card in num_list_set:
                if card > self.flop2_nums[0]:
                    overcards_to_non_top_card_paired_flop2 += 1
            non_top_card_paired_trips_flop2 = True if self.flop2_nums[1] in self.num_list else False
            non_top_card_paired_trips_three_more_overcards_flop2 = True if overcards_to_non_top_card_paired_flop2 >= 3 and non_top_card_paired_trips_flop2 else False
            non_top_card_paired_trips_less_than_three_overcards_flop2 = True if overcards_to_non_top_card_paired_flop2 < 3 and non_top_card_paired_trips_flop2 else False
        
        # Nullify, if I have the non-paired card in my hand I have the house, and this is account for elsewhere.
        if self.flop1_nums[2] in self.num_list:
            top_card_paired_trips_three_more_overcards_flop1 = False
            top_card_paired_trips_less_than_three_overcards_flop1 = False
        if self.flop1_nums[0] in self.num_list:
            non_top_card_paired_trips_three_more_overcards_flop1 = False
            non_top_card_paired_trips_less_than_three_overcards_flop1 = False
        if self.flop2_nums[2] in self.num_list:
            top_card_paired_trips_three_more_overcards_flop2 = False
            top_card_paired_trips_less_than_three_overcards_flop2 = False
        if self.flop2_nums[0] in self.num_list:
            non_top_card_paired_trips_three_more_overcards_flop2 = False
            non_top_card_paired_trips_less_than_three_overcards_flop2 = False
        return top_card_paired_trips_three_more_overcards_flop1, top_card_paired_trips_three_more_overcards_flop2, \
               top_card_paired_trips_less_than_three_overcards_flop1, top_card_paired_trips_less_than_three_overcards_flop2, \
               non_top_card_paired_trips_three_more_overcards_flop1, non_top_card_paired_trips_three_more_overcards_flop2, \
               non_top_card_paired_trips_less_than_three_overcards_flop1, non_top_card_paired_trips_less_than_three_overcards_flop2

    def flopped_trips_tcp_four_more_overcards_flop(self):
        """Adding this because 4 ovecards means 48% of hitting one by the river.

        Note in check below I check that I have trips tcp with 3 or more overcards,
        because that saved me the work of having to check that I have trips and that the
        board is paired on the flop."""
        # Remove duplicated cards; e.g. if I have A Q Q Q in my hand, the 3 Q's should not be counted as 3 overcards
        num_list_set = set(self.num_list)

        flopped_trips_tcp_four_more_overcards_flop1 = True if sum(num > self.flop1_nums[2] for num in num_list_set if num != self.flop1_nums[0]) >= 4 and self.flopped_trips_tcp_three_more_overcards_flop1 else False
        flopped_trips_tcp_four_more_overcards_flop2 = True if sum(num > self.flop2_nums[2] for num in num_list_set if num != self.flop2_nums[0]) >= 4 and self.flopped_trips_tcp_three_more_overcards_flop2 else False
        return flopped_trips_tcp_four_more_overcards_flop1, flopped_trips_tcp_four_more_overcards_flop2

    def nut_straight_on_closed_rainbow_board(self):
        flopped_nut_straight_on_closed_rainbow_flop1 = False
        flopped_nut_straight_on_closed_rainbow_flop2 = False
        if self.is_straight_completed_on_flop1:
            if self.is_flop1_rainbow and self.open_or_closed_straight_flop1 == 'C' and all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                flopped_nut_straight_on_closed_rainbow_flop1 = True
        if self.is_straight_completed_on_flop2:
            if self.is_flop2_rainbow and self.open_or_closed_straight_flop2 == 'C' and all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                flopped_nut_straight_on_closed_rainbow_flop2 = True

        # Nullification - if board paired or flush completed
        # flop1
        flop_suit = [card[1] for card in self.flop1]
        if len(set(flop_suit)) == 1:
            flopped_nut_straight_on_closed_rainbow_flop1 = False
        flop_nums = [card[0] for card in self.flop1]
        if len(set(flop_nums)) < 3:
            flopped_nut_straight_on_closed_rainbow_flop1 = False
        # flop2
        flop_suit = [card[1] for card in self.flop2]
        if len(set(flop_suit)) == 1:
            flopped_nut_straight_on_closed_rainbow_flop2 = False
        flop_nums = [card[0] for card in self.flop2]
        if len(set(flop_nums)) < 3:
            flopped_nut_straight_on_closed_rainbow_flop2 = False

        return flopped_nut_straight_on_closed_rainbow_flop1, flopped_nut_straight_on_closed_rainbow_flop2

    def nut_straight_closed_non_rainbow_flop_no_flush_redraw(self):
        nut_straight_closed_non_rainbow_no_flush_redraw_flop1 = False
        nut_straight_closed_non_rainbow_no_flush_redraw_flop2 = False
        if self.flopped_nut_straight_flop1 and self.is_flush_draw_on_flop1 and not self.flopped_any_flush_draw_flop1:
            nut_straight_closed_non_rainbow_no_flush_redraw_flop1 = True
        if self.flopped_nut_straight_flop2 and self.is_flush_draw_on_flop2 and not self.flopped_any_flush_draw_flop2:
            nut_straight_closed_non_rainbow_no_flush_redraw_flop2 = True
        return nut_straight_closed_non_rainbow_no_flush_redraw_flop1, nut_straight_closed_non_rainbow_no_flush_redraw_flop2

    def flopped_set_completing_closed_straight_other_flop(self):
        flopped_set_flop1_completing_closed_straight_flop2 = False
        flopped_set_flop2_completing_closed_straight_flop1 = False
        if self.open_or_closed_straight_flop1 == 'C':
            nut_straight_num1 = self.two_card_combis_that_complete_the_straight_on_flop1[0][0]
            nut_straight_num2 = self.two_card_combis_that_complete_the_straight_on_flop1[0][1]
            if self.num_list.count(nut_straight_num1) >= 2 and nut_straight_num1 in self.flop1_nums:
                flopped_set_flop1_completing_closed_straight_flop2 = True
            if self.num_list.count(nut_straight_num2) >= 2 and nut_straight_num2 in self.flop1_nums:
                flopped_set_flop1_completing_closed_straight_flop2 = True
        if self.open_or_closed_straight_flop2 == 'C':
            nut_straight_num1 = self.two_card_combis_that_complete_the_straight_on_flop2[0][0]
            nut_straight_num2 = self.two_card_combis_that_complete_the_straight_on_flop2[0][1]
            if self.num_list.count(nut_straight_num1) >= 2 and nut_straight_num1 in self.flop2_nums:
                flopped_set_flop2_completing_closed_straight_flop1 = True
            if self.num_list.count(nut_straight_num2) >= 2 and nut_straight_num2 in self.flop2_nums:
                flopped_set_flop2_completing_closed_straight_flop1 = True
        
        return flopped_set_flop1_completing_closed_straight_flop2, flopped_set_flop2_completing_closed_straight_flop1

    def nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw(self):
        nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop1 = False
        nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop2 = False
        if self.nut_straight_with_AKQJ10_non_rainbow_flop1 and not self.flopped_any_flush_draw_flop1 and self.is_flush_draw_on_flop1:
            nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop1 = True
        if self.nut_straight_with_AKQJ10_non_rainbow_flop2 and not self.flopped_any_flush_draw_flop2 and self.is_flush_draw_on_flop2:
            nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop2 = True
        return nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop1, nut_AKQJ10_straight_non_rainbow_no_flush_redraw_flop2

    def top_two_pair(self):
        """
        Returns True if I have top two pair.
        Also returns the two cards that make up the top two pair.
        """
        top_two_pair_flop1 = False
        top_two_pair_flop2 = False
        top_two_pair_cards_flop1 = []
        top_two_pair_cards_flop2 = []
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]

        if flop1_nums[0] in self.num_list and flop1_nums[1] in self.num_list:
            top_two_pair_flop1 = True
        if flop2_nums[0] in self.num_list and flop2_nums[1] in self.num_list:
            top_two_pair_flop2 = True

        # flop1
        flop_suit = [card[1] for card in self.flop1]
        if len(set(flop_suit)) == 1:
            top_two_pair_flop1 = False
        flop_nums = [card[0] for card in self.flop1]
        if len(set(flop_nums)) < 3:
            top_two_pair_flop1 = False
        # flop2
        flop_suit = [card[1] for card in self.flop2]
        if len(set(flop_suit)) == 1:
            top_two_pair_flop2 = False
        flop_nums = [card[0] for card in self.flop2]
        if len(set(flop_nums)) < 3:
            top_two_pair_flop2 = False

        if top_two_pair_flop1:
            top_two_pair_cards_flop1 = [flop1_nums[0], flop1_nums[1]]
        if top_two_pair_flop2:
            top_two_pair_cards_flop2 = [flop2_nums[0], flop2_nums[1]]

        # Nullify - I believe I should, yes we should dr16_scenario2, can create another function if I want top two pair with something completed
        # Nullify if board paired or flush completed
        # if self.flop1_straight_flush_board_paired_nullified:
        #     top_two_pair_flop1, top_two_pair_cards_flop1 = False, None
        # if self.flop2_straight_flush_board_paired_nullified:
        #     top_two_pair_flop2, top_two_pair_cards_flop2 = False, None

        return top_two_pair_flop1, top_two_pair_flop2, top_two_pair_cards_flop1, top_two_pair_cards_flop2
    
    def flopped_two_pair_with_top_pair(self):
        flopped_two_pair_with_top_pair_flop1 = True if self.flopped_any_two_pair_flop1 and self.flop1_nums[0] in self.num_list else False
        flopped_two_pair_with_top_pair_flop2 = True if self.flopped_any_two_pair_flop2 and self.flop2_nums[0] in self.num_list else False
        return flopped_two_pair_with_top_pair_flop1, flopped_two_pair_with_top_pair_flop2

    def flopped_top_two_pair_on_straight_completed_flop(self):
        flopped_top_two_pair_on_straight_completed_flop1 = True if self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list and self.is_straight_completed_on_flop1 else False
        flopped_top_two_pair_on_straight_completed_flop2 = True if self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list and self.is_straight_completed_on_flop2 else False
        return flopped_top_two_pair_on_straight_completed_flop1, flopped_top_two_pair_on_straight_completed_flop2

    def flopped_three_pair(self):
        flopped_three_pair_flop1 = False
        flopped_three_pair_flop2 = False
        if not self.is_board_paired_on_flop1 and all(num in self.num_list for num in self.flop1_nums):
            flopped_three_pair_flop1 = True
        if not self.is_board_paired_on_flop2 and all(num in self.num_list for num in self.flop2_nums):
            flopped_three_pair_flop2 = True
        return flopped_three_pair_flop1, flopped_three_pair_flop2

    def overpair_on_flop(self):
        """
        Returns True if I have an overpair to the flop.
        """
        count_of_each_nums_in_num_list = Counter(self.num_list)  # Counter(10: 2, 7: 1, 4: 1})
        pairs_in_my_hand = [card for card in count_of_each_nums_in_num_list if count_of_each_nums_in_num_list[card] >= 2]

        no_of_overpair_to_flop1 = 0
        no_of_overpair_to_flop2 = 0
        for num in pairs_in_my_hand:
            if num > self.flop1_nums[0]:
                no_of_overpair_to_flop1 += 1
            if num > self.flop2_nums[0]:
                no_of_overpair_to_flop2 += 1

        return (no_of_overpair_to_flop1 >= 1, no_of_overpair_to_flop2 >= 1,
                no_of_overpair_to_flop1 >= 2, no_of_overpair_to_flop2 >= 2)


    def nut_flush_check(self):
        """
        This function will check if I have the nut flush.
        """
        # N.B. zip() returns tupled items, so don't change the () below
        flop1_nut_flush = True if (self.nut_flush_nums_flop1, self.nut_flush_suit_flop1) in list(zip(self.num_list,self.suit_list)) else False
        flop2_nut_flush = True if (self.nut_flush_nums_flop2, self.nut_flush_suit_flop2) in list(zip(self.num_list,self.suit_list)) else False

        # Check that I have the flush and not just the bare ace
        flop1_nut_flush = True if self.suit_list.count(self.nut_flush_suit_flop1) >= 2 and flop1_nut_flush else False
        flop2_nut_flush = True if self.suit_list.count(self.nut_flush_suit_flop2) >= 2 and flop2_nut_flush else False

        return flop1_nut_flush, flop2_nut_flush

    def second_nut_flush_check(self):
        flop1_second_nut_flush = True if any((self.second_nut_flush_nums_flop1, self.second_nut_flush_suit_flop1) == combi for combi in list(zip(self.num_list, self.suit_list))) else False
        flop2_second_nut_flush = True if (self.second_nut_flush_nums_flop2, self.second_nut_flush_suit_flop2) in list(zip(self.num_list, self.suit_list)) else False
        # check I actually have the flush, i.e. two of the flush suits!
        flop1_second_nut_flush = False if sum(suit == self.second_nut_flush_suit_flop1 for suit in self.suit_list) < 2 else flop1_second_nut_flush
        flop2_second_nut_flush = False if sum(suit == self.second_nut_flush_suit_flop2 for suit in self.suit_list) < 2 else flop2_second_nut_flush
        return flop1_second_nut_flush, flop2_second_nut_flush

    def flopped_flush_above_ten_flop(self):
        flopped_flush_above_ten_flop1 = False
        flopped_flush_above_ten_flop2 = False
        if self.flopped_any_flush_flop1:
            if self.num_list[self.suit_list.index(self.nut_flush_suit_flop1)] >= 10:
                flopped_flush_above_ten_flop1 = True
        if self.flopped_any_flush_flop2:
            if self.num_list[self.suit_list.index(self.nut_flush_suit_flop2)] >= 10:
                flopped_flush_above_ten_flop2 = True
        return flopped_flush_above_ten_flop1, flopped_flush_above_ten_flop2

    def top_set_no_made_flush_straight_checker(self):
        """
        This function will return True if I have top set and there is no made flush or straight on the flop.
        """
        # check if we have top set
        top_set_no_made_flush_straight_flop1 = True if self.flopped_what_set_flop1 == 'top' else False
        top_set_no_made_flush_straight_flop2 = True if self.flopped_what_set_flop2 == 'top' else False

        # check if there are any made flush or straight completed on either flops
        if self.is_flush_completed_on_flop1 or self.is_straight_completed_on_flop1:
            top_set_no_made_flush_straight_flop1 = False
        if self.is_flush_completed_on_flop2 or self.is_straight_completed_on_flop2:
            top_set_no_made_flush_straight_flop2 = False

        return top_set_no_made_flush_straight_flop1, top_set_no_made_flush_straight_flop2

    def flopped_top_or_any_set_nut_flush_draw(self):
        top_set_nut_flush_draw_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.flopped_nut_flush_draw_flop1 else False
        top_set_nut_flush_draw_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.flopped_nut_flush_draw_flop2 else False
        any_set_nut_flush_draw_flop1 = True if self.flopped_what_set_flop1 and self.flopped_nut_flush_draw_flop1 else False
        any_set_nut_flush_draw_flop2 = True if self.flopped_what_set_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return top_set_nut_flush_draw_flop1, top_set_nut_flush_draw_flop2, any_set_nut_flush_draw_flop1, any_set_nut_flush_draw_flop2

    def nut_flush_draw_any_wrap_or_straight(self):
        flopped_non_nut_wrap_nut_flush_draw_flop1 = True if self.flopped_nut_flush_draw_flop1 and self.flopped_any_straight_or_wrap_draw_flop1 else False
        flopped_non_nut_wrap_nut_flush_draw_flop2 = True if self.flopped_nut_flush_draw_flop2 and self.flopped_any_straight_or_wrap_draw_flop2 else False
        return flopped_non_nut_wrap_nut_flush_draw_flop1, flopped_non_nut_wrap_nut_flush_draw_flop2

    def flopped_nut_straight_with_house_or_flush_redraw(self):
        flopped_nut_straight_with_house_flush_redraw_flop1 = False
        flopped_nut_straight_with_house_flush_redraw_flop2 = False

        # check if I flopped any flush draw
        flopped_flopped_any_flush_draw_flop1 = True if self.is_flush_draw_on_flop1 and self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2 else False
        flopped_flopped_any_flush_draw_flop2 = True if self.is_flush_draw_on_flop2 and self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2 else False

        if self.two_card_combis_that_complete_the_straight_on_flop1:
            # check I have nut straight
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                # check if I have set or flush redraw
                if self.flopped_what_set_flop1 or flopped_flopped_any_flush_draw_flop1:
                    flopped_nut_straight_with_house_flush_redraw_flop1 = True

        if self.two_card_combis_that_complete_the_straight_on_flop2:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                if self.flopped_what_set_flop2 or flopped_flopped_any_flush_draw_flop2:
                    flopped_nut_straight_with_house_flush_redraw_flop2 = True

        # Nullified when generating the two card combis for straight
        return flopped_nut_straight_with_house_flush_redraw_flop1, flopped_nut_straight_with_house_flush_redraw_flop2

    def flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop(self):
        """Returns True if I hit the nut straight with higher straight redraw on rainbow board.

        N.B. When calculating flopped_any_wrap_draw_flop, I account for straight completing,
        and only leave in the higher wrap possible to the made straight :)
        """
        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1 = False
        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2 = False
        flopped_nut_straight_higher_straight_redraw_on_any_flop1 = False
        flopped_nut_straight_higher_straight_redraw_on_any_flop2 = False
        if self.flopped_nut_wrap_on_any_flop1 and self.flopped_nut_straight_flop1:
            if self.is_flop1_rainbow:
                flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1 = True
            else:
                flopped_nut_straight_higher_straight_redraw_on_any_flop1 = True

        if self.flopped_nut_wrap_on_any_flop2 and self.flopped_nut_straight_flop2:
            if self.is_flop2_rainbow:
                flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2 = True
            else:
                flopped_nut_straight_higher_straight_redraw_on_any_flop2 = True
        # no need to nullify, if rainbow board and straight completed not possible for flush or board pair.
        return (flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1,
                flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2,
                flopped_nut_straight_higher_straight_redraw_on_any_flop1,
                flopped_nut_straight_higher_straight_redraw_on_any_flop2)


    def nut_straight_with_AKQJ10(self):
        """
        This function will check if I have the AKQJ10 straight, and if it on a rainbow board vs. flush board.
        It will be rated 6.75 if I am on a rainbow board, 6.75 if on a flush board and I have nut flush (latter scenario covered in combo function).
        And it is 6 if on flush board and I don't have flush or I have non-nut flush, so don't need to make the distinction.
        """
        flopped_nut_AKQJ10_straight_flop1 = False
        flopped_nut_AKQJ10_straight_flop2 = False
        flopped_nut_AKQJ10_straight_rainbow_board_flop1 = False
        flopped_nut_AKQJ10_straight_rainbow_board_flop2 = False
        flopped_nut_AKQJ10_straight_non_rainbow_board_flop1 = False
        flopped_nut_AKQJ10_straight_non_rainbow_board_flop2 = False
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        top_5_cards_in_deck = {14, 13, 12, 11, 10}
        # check if I have AKQJ10 nut straight
        if len(set(flop1_nums)) == 3 and all([card in top_5_cards_in_deck for card in flop1_nums]):
            cards_needed_to_make_nut_straight = {card for card in top_5_cards_in_deck if card not in flop1_nums}
            flopped_nut_AKQJ10_straight_flop1 = True if all([card in self.num_list for card in cards_needed_to_make_nut_straight]) else False
        if len(set(flop2_nums)) == 3 and all([card in top_5_cards_in_deck for card in flop2_nums]):
            cards_needed_to_make_nut_straight = {card for card in top_5_cards_in_deck if card not in flop2_nums}
            flopped_nut_AKQJ10_straight_flop2 = True if all([card in self.num_list for card in cards_needed_to_make_nut_straight]) else False

        flop1_suits = [card[1] for card in self.flop1]  # rainbow board
        flop2_suits = [card[1] for card in self.flop2]
        if len(set(flop1_suits)) == 3 and flopped_nut_AKQJ10_straight_flop1:
            flopped_nut_AKQJ10_straight_rainbow_board_flop1 = True
        elif len(set(flop1_suits)) == 2 and flopped_nut_AKQJ10_straight_flop1:
            flopped_nut_AKQJ10_straight_non_rainbow_board_flop1 = True
        if len(set(flop2_suits)) == 3 and flopped_nut_AKQJ10_straight_flop2:
            flopped_nut_AKQJ10_straight_rainbow_board_flop2 = True
        elif len(set(flop2_suits)) == 2 and flopped_nut_AKQJ10_straight_flop2:
            flopped_nut_AKQJ10_straight_non_rainbow_board_flop2 = True

        # Nullification if flush - board cannot be paired if I have straight on the flop
        if self.is_flush_completed_on_flop1:
            flopped_nut_AKQJ10_straight_rainbow_board_flop1 = False
            flopped_nut_AKQJ10_straight_non_rainbow_board_flop1 = False
        if self.is_flush_completed_on_flop2:
            flopped_nut_AKQJ10_straight_rainbow_board_flop2 = False
            flopped_nut_AKQJ10_straight_non_rainbow_board_flop2 = False

        return flopped_nut_AKQJ10_straight_rainbow_board_flop1, flopped_nut_AKQJ10_straight_rainbow_board_flop2,\
               flopped_nut_AKQJ10_straight_non_rainbow_board_flop1, flopped_nut_AKQJ10_straight_non_rainbow_board_flop2

    def AKQJ10_wrap(self):
        """
        This function will return whether I have an AKQJ10 wrap on:
        1) rainbow board
        2) a non-rainbow board

        The only checkI need to do to see if I have AKQJ10 wrap is;
            - any card in the wrap is 14, and I have that wrap of course
            - top two cards of flop are >= 10, and in any wrap combi all cards are >= 10
            If neither of the above are True, then there isn't a AKQJ10 wrap available on the flop.
        """
        AKQJ10_wrap_on_flop1_in_my_hand = False
        AKQJ10_wrap_on_flop2_in_my_hand = False
        for wrap in self.three_card_wrap_combis_on_flop1:
            # Condition 1 in comments above
            if any(card == 14 for card in wrap) and all(card in self.num_list for card in wrap):
                AKQJ10_wrap_on_flop1_in_my_hand = True
            # Condition 2
            if self.flop1_nums[0] >= 10 and self.flop1_nums[1] >= 10:
                if all(card >= 10 for card in wrap) and all(card in self.num_list for card in wrap):
                    AKQJ10_wrap_on_flop1_in_my_hand = True
        
        for wrap in self.three_card_wrap_combis_on_flop2:
            # Condition 1
            if any(card == 14 for card in wrap) and all(card in self.num_list for card in wrap):
                AKQJ10_wrap_on_flop2_in_my_hand = True
            # Condition 2
            if self.flop2_nums[0] >= 10 and self.flop2_nums[1] >= 10:
                if all(card >= 10 for card in wrap) and all(card in self.num_list for card in wrap):
                    AKQJ10_wrap_on_flop2_in_my_hand = True

        # check if rainbow board
        AKQJ10_wrap_on_rainbow_flop1_board = True if AKQJ10_wrap_on_flop1_in_my_hand and self.is_flop1_rainbow else False
        AKQJ10_wrap_on_rainbow_flop2_board = True if AKQJ10_wrap_on_flop2_in_my_hand and self.is_flop2_rainbow else False

        # check if non-rainbow board and if so if I have the flush draw
        AKQJ10_wrap_with_flush_redraw_flop1 = False
        AKQJ10_wrap_with_flush_redraw_flop2 = False

        if AKQJ10_wrap_on_flop1_in_my_hand and self.is_flush_draw_on_flop1:
            if self.flopped_any_flush_draw_flop1:
                AKQJ10_wrap_with_flush_redraw_flop1 = True

        if AKQJ10_wrap_on_flop2_in_my_hand and self.is_flush_draw_on_flop2:
            if self.flopped_any_flush_draw_flop2:
                AKQJ10_wrap_with_flush_redraw_flop2 = True

        # if flush or paired board, rate this hand/function as 0, because the wrap is worthless
        if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1:
            AKQJ10_wrap_on_rainbow_flop1_board = False
            AKQJ10_wrap_with_flush_redraw_flop1 = False
            AKQJ10_wrap_on_flop1_in_my_hand = False
        if self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2:
            AKQJ10_wrap_on_rainbow_flop2_board = False
            AKQJ10_wrap_with_flush_redraw_flop2 = False
            AKQJ10_wrap_on_flop2_in_my_hand = False

        return (AKQJ10_wrap_on_rainbow_flop1_board, AKQJ10_wrap_on_rainbow_flop2_board,
                AKQJ10_wrap_with_flush_redraw_flop1, AKQJ10_wrap_with_flush_redraw_flop2,
                AKQJ10_wrap_on_flop1_in_my_hand, AKQJ10_wrap_on_flop2_in_my_hand)


    def flopped_four_card_nut_wrap_on_flop(self):
        """
        Inspiration and example; old_bot_run7_scenario9
        POSSIBILITY 1)
        J 7 5 on flop and I have 10 9 8 6

        Note that it involves all 3 of the flop cards.
        Gap between first two cards is 4 and then cap between second and third card is 2.

        POSSIBILITY 2)
        J 8 6 and I have Q 10 9 7
        """
        flopped_four_card_wrap_on_flop1 = False
        flopped_four_card_wrap_on_flop2 = False

        # POSSIBILITY 1)
        if self.flop1_nums[0] - self.flop1_nums[1] == 4 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop1_nums[0]-1, self.flop1_nums[0]-2, self.flop1_nums[0]-3, self.flop1_nums[1]-1]):
                flopped_four_card_wrap_on_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 4 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop2_nums[0]-1, self.flop2_nums[0]-2, self.flop2_nums[0]-3, self.flop2_nums[1]-1]):
                flopped_four_card_wrap_on_flop2 = True

        # POSSIBILITY 2)
        if self.flop1_nums[0] - self.flop1_nums[1] == 3 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop1_nums[0]+1, self.flop1_nums[0]-1, self.flop1_nums[0]-2, self.flop1_nums[1]-1]):
                flopped_four_card_wrap_on_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 3 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop2_nums[0]+1, self.flop2_nums[0]-1, self.flop2_nums[0]-2, self.flop2_nums[1]-1]):
                flopped_four_card_wrap_on_flop2 = True

        return flopped_four_card_wrap_on_flop1, flopped_four_card_wrap_on_flop2


    def wrap_top_two_pair_or_two_pair_with_top_pair(self):
        """
        N.B.!!!!!
        Even though name says top two pair, I'll pass it if I have two pair and one of the pairs is the top card, i.e. ACE
        """
        AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = False
        AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = False
        if self.AKQJ10_wrap_on_rainbow_flop1_board and (self.flopped_top_two_pair_flop1 or self.flopped_two_pair_with_top_pair_flop1):
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = True
        if self.AKQJ10_wrap_on_rainbow_flop2_board and (self.flopped_top_two_pair_flop2 or self.flopped_two_pair_with_top_pair_flop2):
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = True

        # NULLIFICATION if board paired or flush completed
        flop_suit = [card[1] for card in self.flop1]
        if len(set(flop_suit)) == 1:
            # Flush completed already, no flush draw
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = False
        flop_nums = [card[0] for card in self.flop1]
        if len(set(flop_nums)) < 3:
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = False
        flop_suit = [card[1] for card in self.flop2]
        if len(set(flop_suit)) == 1:
            # Flush completed already, no flush draw
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = False
        flop_nums = [card[0] for card in self.flop2]
        if len(set(flop_nums)) < 3:
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = False
        return AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1, AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2

    def top_two_pair_above_ten(self):
        flopped_top_two_pair_above_ten_flop1 = False
        flopped_top_two_pair_above_ten_flop2 = False
        if self.flop1_nums[0] >= 10 and self.flop1_nums[1] >= 10:
            flopped_top_two_pair_above_ten_flop1 = True if self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list else False
        if self.flop2_nums[0] >= 10 and self.flop2_nums[1] >= 10:
            flopped_top_two_pair_above_ten_flop2 = True if self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list else False
        # Nullification
        # Not sure I want to nullify - I want to use this when straight completes, and I have top two with nut flush draw for example
        # if not self.nothing_completed_flop1:
        #     flopped_top_two_pair_above_ten_flop1 = False
        # if not self.nothing_completed_flop2:
        #     flopped_top_two_pair_above_ten_flop2 = False
        return flopped_top_two_pair_above_ten_flop1, flopped_top_two_pair_above_ten_flop2

    def flopped_top_two_pair_AK(self):
        flopped_top_two_pair_AK_flop1 = True if self.flopped_top_two_pair_flop1 and 14 in self.flop1_nums and 13 in self.flop1_nums else False
        flopped_top_two_pair_AK_flop2 = True if self.flopped_top_two_pair_flop2 and 14 in self.flop2_nums and 13 in self.flop2_nums else False
        return flopped_top_two_pair_AK_flop1, flopped_top_two_pair_AK_flop2

    def flopped_top_two_pair_AQ(self):
        flopped_top_two_pair_AQ_flop1 = True if self.flopped_top_two_pair_flop1 and 14 in self.flop1_nums and 12 in self.flop1_nums else False
        flopped_top_two_pair_AQ_flop2 = True if self.flopped_top_two_pair_flop2 and 14 in self.flop2_nums and 12 in self.flop2_nums else False
        return flopped_top_two_pair_AQ_flop1, flopped_top_two_pair_AQ_flop2

    def top_two_pair_with_ace_or_king_flop(self):
        top_two_pair_with_ace_or_king_one_toned_flop1 = True if self.flopped_top_two_pair_flop1 and (
                    self.flop1_nums[0] == 14 or self.flop1_nums[0] == 13) else False
        top_two_pair_with_ace_or_king_one_toned_flop2 = True if self.flopped_top_two_pair_flop2 and (
                    self.flop2_nums[0] == 14 or self.flop2_nums[0] == 13) else False
        return top_two_pair_with_ace_or_king_one_toned_flop1, top_two_pair_with_ace_or_king_one_toned_flop2

    def top_two_pair_with_ace_or_king_one_toned_flop(self):
        top_two_pair_with_ace_or_king_one_toned_flop1 = True if self.flopped_top_two_pair_flop1 and (self.flop1_nums[0] == 14 or self.flop1_nums[0] == 13) and self.flop1_one_toned else False
        top_two_pair_with_ace_or_king_one_toned_flop2 = True if self.flopped_top_two_pair_flop2 and (self.flop2_nums[0] == 14 or self.flop2_nums[0] == 13) and self.flop2_one_toned else False
        return top_two_pair_with_ace_or_king_one_toned_flop1, top_two_pair_with_ace_or_king_one_toned_flop2

    def flopped_any_set_on_dry_flop(self):
        flopped_any_set_on_dry_flop1 = True if self.flopped_what_set_flop1 and self.dry_flop1 else False
        flopped_any_set_on_dry_flop2 = True if self.flopped_what_set_flop2 and self.dry_flop2 else False
        return flopped_any_set_on_dry_flop1, flopped_any_set_on_dry_flop2

    def flopped_any_set_on_one_toned_flop(self):
        flopped_any_set_on_one_toned_flop1 = True if self.flopped_what_set_flop1 and self.flop1_one_toned else False
        flopped_any_set_on_one_toned_flop2 = True if self.flopped_what_set_flop2 and self.flop2_one_toned else False
        return flopped_any_set_on_one_toned_flop1, flopped_any_set_on_one_toned_flop2

    def AKQJ10_wrap_nut_flush_draw(self):
        AKQJ10_wrap_nut_flush_draw_flop1 = True if self.AKQJ10_wrap_with_flush_redraw_flop1 and self.flopped_nut_flush_draw_flop1 else False
        AKQJ10_wrap_nut_flush_draw_flop2 = True if self.AKQJ10_wrap_with_flush_redraw_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return AKQJ10_wrap_nut_flush_draw_flop1, AKQJ10_wrap_nut_flush_draw_flop2

    def nut_flush_draw_inside_straight_draw_flop(self):
        flopped_nut_flush_draw_inside_straight_draw_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flopped_nut_flush_draw_flop1 else False
        flopped_nut_flush_draw_inside_straight_draw_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return flopped_nut_flush_draw_inside_straight_draw_flop1, flopped_nut_flush_draw_inside_straight_draw_flop2

    def flopped_flush_draw_ten_high_at_least_flop(self):
        flopped_flush_draw_ten_high_at_least_flop1 = True if self.flopped_nut_flush_draw_flop1 else False
        flopped_flush_draw_ten_high_at_least_flop2 = True if self.flopped_nut_flush_draw_flop2 else False
        # ten or higher flush draw on board paired flop
        flopped_flush_draw_above_ten_with_board_pair_flop1 = False
        flopped_flush_draw_above_ten_with_board_pair_flop2 = False

        flopped_num_of_flush_flop1 = 0
        flopped_num_of_flush_flop2 = 0
        if self.nut_flush_draw_suit_on_flop1:
            if self.nut_flush_draw_suit_on_flop1 in self.suit_list:
                flopped_num_of_flush_flop1 = self.num_list[self.suit_list.index(self.nut_flush_draw_suit_on_flop1)]
        if self.nut_flush_draw_suit_on_flop2:
            if self.nut_flush_draw_suit_on_flop2 in self.suit_list:
                flopped_num_of_flush_flop2 = self.num_list[self.suit_list.index(self.nut_flush_draw_suit_on_flop2)]
        if flopped_num_of_flush_flop1 >= 10:
            flopped_flush_draw_ten_high_at_least_flop1 = True
        if flopped_num_of_flush_flop2 >= 10:
            flopped_flush_draw_ten_high_at_least_flop2 = True
        if self.is_board_paired_on_flop1 and flopped_flush_draw_ten_high_at_least_flop1:
            flopped_flush_draw_above_ten_with_board_pair_flop1 = True
        if self.is_board_paired_on_flop2 and flopped_flush_draw_ten_high_at_least_flop2:
            flopped_flush_draw_above_ten_with_board_pair_flop2 = True
        # Nullification
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flopped_flush_draw_ten_high_at_least_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flopped_flush_draw_ten_high_at_least_flop2 = False

        return (flopped_flush_draw_ten_high_at_least_flop1, flopped_flush_draw_ten_high_at_least_flop2,
                flopped_flush_draw_above_ten_with_board_pair_flop1, flopped_flush_draw_above_ten_with_board_pair_flop2)

    def nut_flush_nut_wrap_draw(self):
        nut_flush_nut_wrap_draw_flop1 = True if self.flopped_nut_wrap_on_any_flop1 and self.flopped_nut_flush_draw_flop1 else False
        nut_flush_nut_wrap_draw_flop2 = True if self.flopped_nut_wrap_on_any_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return nut_flush_nut_wrap_draw_flop1, nut_flush_nut_wrap_draw_flop2

    def open_ended_nut_straight_draw_flop(self):
        open_ended_nut_straight_draw_flop1 = False
        open_ended_nut_straight_draw_flop2 = False
        if self.two_card_straight_draw_combi_flop1:
            if all(card in self.num_list for card in self.two_card_straight_draw_combi_flop1[0]):
                open_ended_nut_straight_draw_flop1 = True
        if self.two_card_straight_draw_combi_flop2:
            if all(card in self.num_list for card in self.two_card_straight_draw_combi_flop2[0]):
                open_ended_nut_straight_draw_flop2 = True
        return open_ended_nut_straight_draw_flop1, open_ended_nut_straight_draw_flop2

    def nut_flush_draw_and_open_ended_straight(self):
        """ Returns True if I have the nut flush draw and an open-ended straight draw"""
        nut_flush_open_ended_straight_draw_flop1 = False
        nut_flush_open_ended_straight_draw_flop2 = False

        if self.flopped_nut_flush_draw_flop1:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_card_straight_draw_combi_flop1):
                nut_flush_open_ended_straight_draw_flop1 = True
        if self.flopped_nut_flush_draw_flop2:
            if any(all(card in self.num_list for card in two_card_combi) for two_card_combi in self.two_card_straight_draw_combi_flop2):
                nut_flush_open_ended_straight_draw_flop2 = True

        # Nullify - two_card_straight_draw in the function it is already nullified no need to do it here
        return nut_flush_open_ended_straight_draw_flop1, nut_flush_open_ended_straight_draw_flop2

    def any_straight_or_wrap_draw_in_my_hand(self):
        """Returns True if I have ANY straight or wrap draw on the flop"""
        flopped_any_wrap_draw_flop1 = False
        flopped_any_wrap_draw_flop2 = False
        flopped_any_straight_draw_flop1 = False
        flopped_any_straight_draw_flop2 = False
        # check if there is a wrap possible on flop and if I have any wrap
        if any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1):
            flopped_any_wrap_draw_flop1 = True
        if any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2):
            flopped_any_wrap_draw_flop2 = True
        # check if there is a straight draw possible and if I have it
        if any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop1):
            flopped_any_straight_draw_flop1 = True
        if any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop2):
            flopped_any_straight_draw_flop2 = True
        # nullify if any of these completed: flush, board pair or straight
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flopped_any_wrap_draw_flop1 = False
            flopped_any_straight_draw_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flopped_any_wrap_draw_flop2 = False
            flopped_any_straight_draw_flop2 = False
        return flopped_any_straight_draw_flop1, flopped_any_straight_draw_flop2,\
               flopped_any_wrap_draw_flop1, flopped_any_wrap_draw_flop2
    
    def flopped_any_straight_draw_on_straight_completed_flop(self):
        """
        Initially I was writing out combis, but actually no need- if I have any combis from 
        two_card_straight_draw_combi; then I have a straight draw! 
        Even if the straight is already completed.
        """
        flopped_straight_draw_on_straight_completed_board_flop1 = True if self.flopped_any_straight_draw_flop1 and self.is_straight_completed_on_flop1 else False
        flopped_straight_draw_on_straight_completed_board_flop2 = True if self.flopped_any_straight_draw_flop2 and self.is_straight_completed_on_flop2 else False
        return flopped_straight_draw_on_straight_completed_board_flop1, flopped_straight_draw_on_straight_completed_board_flop2

    def flopped_non_nutted_straight_draw_on_straight_completed_flop_gen(self):
        """
        This will cover cases like:
        1) FLOP 10 9 8, and I have 11 + one of the three cards on the flop
        2) FLOP 10 8 7, and I have 9 + one of the three cards on the flop
        3) FLOP 10 9 7, and I have 8 + one of the three cards on the flop

        N.B. let's only add it if it is nutted, and open-ended.
        e.g. for 10 8 7, we could technically have 10 11 in my hand, but then that only leave 9 to complete
        the straight, so I won't include this and will only include something like 10 9 or 9 8, where
        there is open-ended to complete my straight.

        More types; from bot_run46_scenario5
        - This is a follow on from 2) and 3) above, let's say 10 9 7.
        If I don't have a gap card but have one higher 11 and one of the 10 9 7 , AND 13 in my hand.
        Then a 12 gives me the nut straight and 8 gives me a non-nut straight.

        Same for 10 8 7;
        Actually no, it only works if first two cards are running!
        """
        flopped_non_nutted_straight_draw_on_straight_completed_flop = False
        flopped_non_nutted_straight_draw_on_straight_completed_flop1 = False
        flopped_non_nutted_straight_draw_on_straight_completed_flop2 = False

        for flop_nums in [self.flop1_nums, self.flop2_nums]:
            # 1
            if flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] == 1:
                if flop_nums[0] + 1 in self.num_list and any(num in self.num_list for num in [flop_nums[0], flop_nums[1], flop_nums[2]]):
                    flopped_non_nutted_straight_draw_on_straight_completed_flop = True
            # 2
            if flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] == 1:
                if flop_nums[0] - 1 in self.num_list and any(num in self.num_list for num in [flop_nums[0], flop_nums[1], flop_nums[2]]):
                    flopped_non_nutted_straight_draw_on_straight_completed_flop = True
            # 3
            if flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] == 2:
                if flop_nums[1] - 1 in self.num_list and any(num in self.num_list for num in [flop_nums[0], flop_nums[1], flop_nums[2]]):
                    flopped_non_nutted_straight_draw_on_straight_completed_flop = True
                # special case, see bottom of function description;
                if flop_nums[0] + 1 in self.num_list and flop_nums[0] + 3 in self.num_list and any(num in self.num_list for num in [flop_nums[0], flop_nums[1], flop_nums[2]]):
                    flopped_non_nutted_straight_draw_on_straight_completed_flop = True

            if flop_nums == self.flop1_nums:
                flopped_non_nutted_straight_draw_on_straight_completed_flop1 = flopped_non_nutted_straight_draw_on_straight_completed_flop
            else:
                flopped_non_nutted_straight_draw_on_straight_completed_flop2 = flopped_non_nutted_straight_draw_on_straight_completed_flop
        
        return flopped_non_nutted_straight_draw_on_straight_completed_flop1, flopped_non_nutted_straight_draw_on_straight_completed_flop2

    def three_straight_blockers_same_num_flop(self):
        """ Returns True if I have three of the same num straight blockers,
        e.g. if flop is 9 10 11 and I hold Q Q Q, then this returns true."""
        three_straight_blockers_same_num_flop1 = False
        three_straight_blockers_same_num_flop2 = False
        if self.two_card_combis_that_complete_the_straight_on_flop1:
            if (self.num_list.count(self.two_card_combis_that_complete_the_straight_on_flop1[0][0]) + self.flop2_nums.count(
                    self.two_card_combis_that_complete_the_straight_on_flop1[0][0]) >= 3) or \
                (self.num_list.count(self.two_card_combis_that_complete_the_straight_on_flop1[0][1]) + self.flop2_nums.count(
                    self.two_card_combis_that_complete_the_straight_on_flop1[0][1]) >= 3):
                three_straight_blockers_same_num_flop1 = True
        if self.two_card_combis_that_complete_the_straight_on_flop2:
            if (self.num_list.count(self.two_card_combis_that_complete_the_straight_on_flop2[0][0]) + self.flop1_nums.count(
                    self.two_card_combis_that_complete_the_straight_on_flop2[0][0]) >= 3) or \
                (self.num_list.count(self.two_card_combis_that_complete_the_straight_on_flop2[0][1]) + self.flop1_nums.count(
                    self.two_card_combis_that_complete_the_straight_on_flop2[0][1]) >= 3):
                three_straight_blockers_same_num_flop2 = True
        return three_straight_blockers_same_num_flop1, three_straight_blockers_same_num_flop2

    def any_two_straight_blockers_flop(self):
        """
        Inspo: new_bot_run30 scenario12;
        3 4 7 and e.g. one 5 in my hand and one 5 on other flop.
        """
        any_two_straight_blockers_in_my_hand_flop1 = False
        any_two_straight_blockers_in_my_hand_flop2 = False

        # 10 8 7 on flop, and any two of 11 or 9 in my hand or on other flop
        if self.flop1_nums[0] - self.flop1_nums[1] == 2 and self.flop1_nums[1] - self.flop1_nums[2] == 1:
            if (self.num_list.count(self.flop1_nums[1] + 1) + self.flop2_nums.count(self.flop1_nums[1] + 1) +
                    self.num_list.count(self.flop1_nums[0] + 1) + self.flop2_nums.count(self.flop1_nums[0] + 1)>= 2):
                any_two_straight_blockers_in_my_hand_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 2 and self.flop2_nums[1] - self.flop2_nums[2] == 1:
            if (self.num_list.count(self.flop2_nums[1] + 1) + self.flop1_nums.count(self.flop2_nums[1] + 1) +
                self.num_list.count(self.flop2_nums[0] + 1) + self.flop1_nums.count(self.flop2_nums[0] + 1) >= 2):
                any_two_straight_blockers_in_my_hand_flop2 = True
        # 10 9 7
        if self.flop1_nums[0] - self.flop1_nums[1] == 1 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            if (self.num_list.count(self.flop1_nums[1] - 1) + self.flop2_nums.count(self.flop1_nums[1] - 1) +
                    self.num_list.count(self.flop1_nums[0] + 1) + self.flop2_nums.count(self.flop1_nums[0] + 1)>= 2):
                any_two_straight_blockers_in_my_hand_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 1 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            if (self.num_list.count(self.flop2_nums[1] - 1) + self.flop1_nums.count(self.flop2_nums[1] - 1) +
                    self.num_list.count(self.flop2_nums[0] + 1) + self.flop1_nums.count(self.flop2_nums[0] + 1)>= 2):
                any_two_straight_blockers_in_my_hand_flop2 = True

        # 7 6 3
        if self.flop1_nums[0] - self.flop1_nums[1] == 1 and self.flop1_nums[1] - self.flop1_nums[2] == 3:
            if (self.num_list.count(self.flop1_nums[1] - 1) + self.flop2_nums.count(self.flop1_nums[1] - 1) +
                self.num_list.count(self.flop1_nums[1] - 2) + self.flop2_nums.count(self.flop1_nums[1] - 2)>= 2):
                any_two_straight_blockers_in_my_hand_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 1 and self.flop2_nums[1] - self.flop2_nums[2] == 3:
            if (self.num_list.count(self.flop2_nums[1] - 1) + self.flop1_nums.count(self.flop2_nums[1] - 1) +
                self.num_list.count(self.flop2_nums[1] - 2) + self.flop1_nums.count(self.flop2_nums[1] - 2)>= 2):
                any_two_straight_blockers_in_my_hand_flop2 = True

        # 14 11 10
        if self.flop1_nums[0] - self.flop1_nums[1] == 3 and self.flop1_nums[1] - self.flop1_nums[2] == 1:
            if (self.num_list.count(self.flop1_nums[0] - 1) + self.flop2_nums.count(self.flop1_nums[0] - 1) +
                self.num_list.count(self.flop1_nums[0] - 2) + self.flop2_nums.count(self.flop1_nums[0] - 2) >= 2):
                any_two_straight_blockers_in_my_hand_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 3 and self.flop2_nums[1] - self.flop2_nums[2] == 1:
            if (self.num_list.count(self.flop2_nums[0] - 1) + self.flop1_nums.count(self.flop2_nums[0] - 1) +
                self.num_list.count(self.flop2_nums[0] - 2) + self.flop1_nums.count(self.flop2_nums[0] - 2) >= 2):
                any_two_straight_blockers_in_my_hand_flop2 = True

        return any_two_straight_blockers_in_my_hand_flop1, any_two_straight_blockers_in_my_hand_flop2


    def two_same_straight_blockers_flop(self):
        """
        Inspiration is bot_run24 recent scenario1.

        Return True if I have two straight blockers in my hand.

        e.g. 8 8 7 in my hand and flop is 9 7 6.


        LATER on added (from new_bot_run5_scenario7).
        7 6 3 on the flop, and I have 5 5 in my hand, and actually there is a 5 on the other board too.

        N.B. LATER old_bot_run6_1; I'm changing it so that 2 blockers in my hand or on other flop;
        does it make any difference? I don't think so.
        """
        two_straight_blockers_in_my_hand_flop1 = False
        two_straight_blockers_in_my_hand_flop2 = False
        num_blocker_flop1 = None
        num_blocker_flop2 = None

        if self.flop1_nums[0] - self.flop1_nums[1] == 2 and self.flop1_nums[1] - self.flop1_nums[2] == 1:
            # 10 8 7 on flop, and I have two 9's in my hand
            if self.num_list.count(self.flop1_nums[1] + 1) + self.flop2_nums.count(self.flop1_nums[1] + 1) >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[1] + 1
        if self.flop2_nums[0] - self.flop2_nums[1] == 2 and self.flop2_nums[1] - self.flop2_nums[2] == 1:
            # 10 8 7 on flop, and I have two 9's in my hand
            if self.num_list.count(self.flop2_nums[1] + 1) + self.flop1_nums.count(self.flop2_nums[1] + 1) >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[1] + 1
        if self.flop1_nums[0] - self.flop1_nums[1] == 1 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            # 10 9 7 on flop, and I have two 8's in my hand
            if self.num_list.count(self.flop1_nums[1] - 1) + self.flop2_nums.count(self.flop1_nums[1] - 1) >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[1] - 1
        if self.flop2_nums[0] - self.flop2_nums[1] == 1 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            # 10 9 7 on flop, and I have two 8's in my hand
            if self.num_list.count(self.flop2_nums[1] - 1) + self.flop1_nums.count(self.flop2_nums[1] - 1) >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[1] - 1

        # see comments, this was added later
        if self.flop1_nums[0] - self.flop1_nums[1] == 1 and self.flop1_nums[1] - self.flop1_nums[2] == 3:
            # 7 6 3 on flop and 5 5 in my hand
            if self.num_list.count(self.flop1_nums[1] - 1) + self.flop2_nums.count(self.flop1_nums[1] - 1) >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[1] - 1
            if  self.num_list.count(self.flop1_nums[1] - 2) + self.flop2_nums.count(self.flop1_nums[1] - 2) >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[1] - 2
        if self.flop2_nums[0] - self.flop2_nums[1] == 1 and self.flop2_nums[1] - self.flop2_nums[2] == 3:
            # 7 6 3 on flop and 5 5 in my hand
            if self.num_list.count(self.flop2_nums[1] - 1) + self.flop1_nums.count(self.flop2_nums[1] - 1) >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[1] - 1
            if self.num_list.count(self.flop2_nums[1] - 2) + self.flop1_nums.count(self.flop2_nums[1] - 2) >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[1] - 2

        # see comments, this was added even later than above
        if self.flop1_nums[0] - self.flop1_nums[1] == 3 and self.flop1_nums[1] - self.flop1_nums[2] == 1:
            # 14 11 10 and 13 13 in my hand
            if self.num_list.count(self.flop1_nums[0] - 1) + self.flop2_nums.count(self.flop1_nums[0] - 1)  >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[0] - 1
            if self.num_list.count(self.flop1_nums[0] - 2) + self.flop2_nums.count(self.flop1_nums[0] - 2)  >= 2:
                two_straight_blockers_in_my_hand_flop1 = True
                num_blocker_flop1 = self.flop1_nums[0] - 2
        if self.flop2_nums[0] - self.flop2_nums[1] == 3 and self.flop2_nums[1] - self.flop2_nums[2] == 1:
            # 14 11 10 and 13 13 in my hand
            if self.num_list.count(self.flop2_nums[0] - 1) + self.flop1_nums.count(self.flop2_nums[0] - 1)  >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[0] - 1
            if self.num_list.count(self.flop2_nums[0] - 2) + self.flop1_nums.count(self.flop2_nums[0] - 2)  >= 2:
                two_straight_blockers_in_my_hand_flop2 = True
                num_blocker_flop2 = self.flop2_nums[0] - 2

        # Special case if AKQJ10 straight completed; then any of the straight blockers will be nut straight blockers :)
        if self.is_straight_completed_on_flop1:
            if self.two_card_combis_that_complete_the_straight_on_flop1 and all(num in [10, 11, 12, 13, 14] for num in self.flop1_nums):
                for num in self.two_card_combis_that_complete_the_straight_on_flop1[0]:  # there should only be one combi completing straight :)
                    if self.num_list.count(num) + self.flop2_nums.count(num) >=2:
                        two_straight_blockers_in_my_hand_flop1 = True
                        num_blocker_flop1 = num
        if self.is_straight_completed_on_flop2:
            if self.two_card_combis_that_complete_the_straight_on_flop2 and all(num in [10, 11, 12, 13, 14] for num in self.flop2_nums):
                for num in self.two_card_combis_that_complete_the_straight_on_flop2[0]:  # there should only be one combi completing straight :)
                    if self.num_list.count(num) + self.flop1_nums.count(num) >=2:
                        two_straight_blockers_in_my_hand_flop2 = True
                        num_blocker_flop2 = num

        return (two_straight_blockers_in_my_hand_flop1, two_straight_blockers_in_my_hand_flop2,
                num_blocker_flop1, num_blocker_flop2)

    def flopped_backdoor_wrap_on_flop(self):
        """
        The inspo for this is bot_run46 scenario4 flop2.

        Where I have 10 8 7, and there is a 6 on the flop.
        9 on the turn would give me a nut wrap on the turn.

        Similarly, if I have 9 8 7, and 6 on flop, a 5 or 10 would give me nut wrap.

        The way to code it is that if I have 3 running cards with NO GAP or ONE GAP.
        For NO GAP:
        And there is a card on the flop that is one card lower than the lowest of the three card combi or
        one card higher than the three card combi.

        For ONE GAP:
        Only code it if there is a card on the flop that is one num lower than the lowest of the three card combi.
        """
        # three card running combis in my hand with one or less gaps
        flopped_backdoor_wrap_on_flop1 = False
        flopped_backdoor_wrap_on_flop2 = False
        for num in range(len(self.num_list)-2):
            # no gaps
            if self.num_list[num] - self.num_list[num+1] == 1 and self.num_list[num+1] - self.num_list[num+2] == 1:
                # 8 7 6 and flop_nums[0] is 5
                if self.flop1_nums[0] == self.num_list[num+2] - 1:
                    flopped_backdoor_wrap_on_flop1 = True
                # 8 7 6 and flop_nums[0] is 9
                if self.flop1_nums[0] == self.num_list[num] + 1 and self.flop1_nums[1] < self.num_list[num+2]:
                    flopped_backdoor_wrap_on_flop1 = True
                # exactly same as above but for flop2
                if self.flop2_nums[0] == self.num_list[num+2] - 1:
                    flopped_backdoor_wrap_on_flop2 = True
                if self.flop2_nums[0] == self.num_list[num] + 1 and self.flop2_nums[1] < self.num_list[num+2]:
                    flopped_backdoor_wrap_on_flop2 = True

                # consider making backdoor wrap with second num on flop
                if self.flop1_nums[1] == self.num_list[num + 2] - 1 and self.flop1_nums[0] > self.num_list[num] + 2:
                    flopped_backdoor_wrap_on_flop1 = True
                if self.flop2_nums[1] == self.num_list[num + 2] - 1 and self.flop2_nums[0] > self.num_list[num] + 2:
                    flopped_backdoor_wrap_on_flop2 = True

                if self.flop1_nums[1] == self.num_list[num] + 1 and self.flop1_nums[2] < self.num_list[num+2]:
                    flopped_backdoor_wrap_on_flop1 = True
                if self.flop2_nums[1] == self.num_list[num] + 1 and self.flop2_nums[2] < self.num_list[num+2]:
                    flopped_backdoor_wrap_on_flop2 = True

            # one gap - btw first two cards
            # 10 8 7 and flop_num[0] = 6 ; 9 on turn gives me wrap draw
            # or 10 9 7
            # N.B. I've done the calculations and the above two scenarios 10 8 7 and 10 9 7 require the same cards
            if (self.num_list[num] - self.num_list[num + 1] == 2 and self.num_list[num + 1] - self.num_list[num + 2] == 1) or \
                (self.num_list[num] - self.num_list[num + 1] == 1 and self.num_list[num + 1] - self.num_list[num + 2] == 2):
                if self.flop1_nums[0] == self.num_list[num + 2] - 1:
                    flopped_backdoor_wrap_on_flop1 = True
                if self.flop2_nums[0] == self.num_list[num + 2] - 1:
                    flopped_backdoor_wrap_on_flop2 = True

                # same as above but using second flop num card, the first num card on flop needs to be some ways away
                if self.flop1_nums[1] == self.num_list[num + 2] - 1 and self.flop1_nums[0] > self.num_list[num] + 2:
                    flopped_backdoor_wrap_on_flop1 = True
                if self.flop2_nums[1] == self.num_list[num + 2] - 1 and self.flop2_nums[0] > self.num_list[num] + 2:
                    flopped_backdoor_wrap_on_flop2 = True

        # edge case with AKQJ10
        # If I have 3 of the AKQJ10 in my hand, and 1 of the other ones is on the flop, then I have backdoor wrap
        AKQJ10 = [14, 13, 12, 11, 10]
        num_list_set = set(self.num_list)
        if sum(num for num in AKQJ10 if num in num_list_set) >= 3:
            if any(num for num in AKQJ10 if num in self.flop1_nums and num not in num_list_set):
                flopped_backdoor_wrap_on_flop1 = True
            if any(num for num in AKQJ10 if num in self.flop2_nums and num not in num_list_set):
                flopped_backdoor_wrap_on_flop2 = True

        return flopped_backdoor_wrap_on_flop1, flopped_backdoor_wrap_on_flop2


    def flopped_inside_straight_draw_and_overpair_one_toned_flop(self):
        flopped_inside_straight_draw_and_overpair_one_toned_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flop1_one_toned and self.overpair_on_flop1 else False
        flopped_inside_straight_draw_and_overpair_one_toned_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flop2_one_toned and self.overpair_on_flop2 else False
        
        return flopped_inside_straight_draw_and_overpair_one_toned_flop1, flopped_inside_straight_draw_and_overpair_one_toned_flop2

    def flopped_flush_and_wrap_draws_above_ten(self):
        flopped_flush_and_wrap_draws_above_ten_flop1 = False
        flopped_flush_and_wrap_draws_above_ten_flop2 = False
        # find how high my flush draw is
        flush_draw_flop1_above_ten = False
        flush_draw_flop2_above_ten = False
        if self.flopped_any_flush_draw_flop1:
            flush_suit_index = self.suit_list.index(self.nut_flush_draw_suit_on_flop1)
            flush_draw_flop1_above_ten = True if self.num_list[flush_suit_index] >= 10 else False

        if self.flopped_any_flush_draw_flop2:
            flush_suit_index = self.suit_list.index(self.nut_flush_draw_suit_on_flop2)
            flush_draw_flop2_above_ten = True if self.num_list[flush_suit_index] >= 10 else False

        # wrap draw with num above 10, and wrap in my hand
        for wrap_combi in self.three_card_wrap_combis_on_flop1:
            if all(card in self.num_list for card in wrap_combi):
                if any(card > 10 for card in wrap_combi) and flush_draw_flop1_above_ten:
                    flopped_flush_and_wrap_draws_above_ten_flop1 = True
        for wrap_combi in self.three_card_wrap_combis_on_flop2:
            if all(card in self.num_list for card in wrap_combi):
                if any(card > 10 for card in wrap_combi) and flush_draw_flop2_above_ten:
                    flopped_flush_and_wrap_draws_above_ten_flop2 = True
        return flopped_flush_and_wrap_draws_above_ten_flop1, flopped_flush_and_wrap_draws_above_ten_flop2

    def flopped_backdoor_nut_flush_draw(self):
        """Not so straight forward because Ace might not be the nut flush!

        Way to do it is to find any suit count in your hand that is equal to or higher than 2.
        Then if you do index on that suit, and search up the corresponding num, it will be
        the larger of the two, and then you can check if it is the nut flush draw!"""
        backdoor_nut_flush_flop1 = False
        backdoor_nut_flush_flop2 = False
        backdoor_any_flush_flop1 = False
        backdoor_any_flush_flop2 = False
        my_hand = list(map(list, zip(self.num_list, self.suit_list)))
        suit_count_higher_than_two_in_my_hand = set([suit for suit in self.suit_list if self.suit_list.count(suit) >= 2])
        potential_nut_flush_draw_num_suit = []
        if suit_count_higher_than_two_in_my_hand:
            # TODO: bot errored out here once - with index out of range error in the below line
            try:
                potential_nut_flush_draw_num_suit = [[self.num_list[self.suit_list.index(suit)], suit] for suit in suit_count_higher_than_two_in_my_hand]
            except:
                import os
                os.system(
                    f"echo 'breakpoint hit pleasae look'")
                os.system(
                    "say 'breakpoint hit pleasae look'")
                print('fix error, see where we are in breakpoint')
                breakpoint()


        nut_flush_num_suits_flop1 = []
        nut_flush_num_suits_flop2 = []

        potential_flush_num = 14
        for num,suit in potential_nut_flush_draw_num_suit:
            if suit in self.flop1_suits:
                backdoor_any_flush_flop1 = True
            if num == 14 and suit in self.flop1_suits:
                backdoor_nut_flush_flop1 = True
            else:
                if [potential_flush_num, suit] in self.flop1 or [potential_flush_num, suit] in self.flop2:
                    potential_flush_num -= 1
                else:
                    nut_flush_num_suits_flop1.append([potential_flush_num, suit])

        # below not quite right need to fix
        potential_flush_num = 14
        for num, suit in potential_nut_flush_draw_num_suit:
            if suit in self.flop2_suits:
                backdoor_any_flush_flop2 = True
            if num == 14 and suit in self.flop2_suits:
                backdoor_nut_flush_flop2 = True
            else:
                if [potential_flush_num, suit] in self.flop1 or [potential_flush_num, suit] in self.flop2:
                    potential_flush_num -= 1
                else:
                    nut_flush_num_suits_flop2.append([potential_flush_num, suit])

        for combi in nut_flush_num_suits_flop1:
            if combi in my_hand:
                backdoor_nut_flush_flop1 = True
        for combi in nut_flush_num_suits_flop2:
            if combi in my_hand:
                backdoor_nut_flush_flop2 = True
        return backdoor_nut_flush_flop1, backdoor_nut_flush_flop2, backdoor_any_flush_flop1, backdoor_any_flush_flop2

    def flopped_two_backdoor_flush_draws(self):
        flop1_suits_set = set(self.flop1_suits)
        flop2_suits_set = set(self.flop2_suits)
        count_flop1_backdoor_suits_in_my_hand = 0
        count_flop2_backdoor_suits_in_my_hand = 0
        for suit in flop1_suits_set:
            if self.suit_list.count(suit) >= 2:
                count_flop1_backdoor_suits_in_my_hand += 1
        for suit in flop2_suits_set:
            if self.suit_list.count(suit) >= 2:
                count_flop2_backdoor_suits_in_my_hand += 1
        return count_flop1_backdoor_suits_in_my_hand >= 2, count_flop2_backdoor_suits_in_my_hand >= 2

    def top_two_pair_with_nut_flush_draw_on_straight_completed_flop(self):
        flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop1 = True if self.is_straight_completed_on_flop1 and self.flopped_top_two_pair_with_nut_flush_draw_flop1 else False
        flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop2 = True if self.is_straight_completed_on_flop2 and self.flopped_top_two_pair_with_nut_flush_draw_flop2 else False
        return flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop1, flopped_top_two_pair_with_nut_flush_draw_on_straight_completed_flop2

    def flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop(self):
        flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop1 = True if self.flopped_top_two_pair_flop1 and (self.is_flop1_rainbow or self.flop1_one_toned) and self.flop1_nums[0] in (14, 13) else False
        flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop2 = True if self.flopped_top_two_pair_flop2 and (self.is_flop2_rainbow or self.flop2_one_toned) and self.flop2_nums[0] in (14, 13) else False
        return flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop1, flopped_top_two_pair_one_toned_or_rainbow_with_ace_or_king_flop2
        
    def flopped_nut_straight_draws(self):
        """There are times I want to rate my hands if I have nutted straight draws
        That is on
        e.g. 10 9 board ; 12,11 and 11, 8 would be nutted, (8 7 would not be)
        e.g. 10 8 board ; 11 9 and 9 7 would be nutted
        e.g. 10 7 board ; 9 8  would be nutted

        And only consider second and third card if first and second card are >= 4 away and there is no straight draw between first two cards.

        N.B. there is a caveat where the nums are greater than 10;
        11 10, then the usual 12, 13 makes the nut straight draw
        12 10, usual 13 11
        13 10, usual 12 11

        12 11, then the usual 13 10 makes the nut straight
        13 11, 14 12 DOES NOT make nut straight draw (we only want open-ended)
               however 12, 10 make the nut straight
        13 12, then 11 10 is the nut straight (not the usual 15 14)

        I believe the above are the only caveats. Eveyrthing else falls into the usual calculation of nut straight draws.


        # ADDED later - see function description of bot_run60_scenario6
        Three gapper between first and second flop cards and second and third flop cards;
        I have 8 clean outs to hit nut straight on turn!
        """
        flopped_nut_straight_draw_flop1 = False
        flopped_nut_straight_draw_flop2 = False
        flopped_nut_straight_draw_flop = False

        for flop_nums in [self.flop1_nums, self.flop2_nums]:
            if flop_nums[0] - flop_nums[1] == 1:
                if flop_nums[0] + 1 in self.num_list and flop_nums[0] + 2 in self.num_list:
                    flopped_nut_straight_draw_flop = True
            if flop_nums[0] - flop_nums[1] == 2:
                if flop_nums[0] - 1 in self.num_list and flop_nums[0] + 1 in self.num_list:
                    flopped_nut_straight_draw_flop = True
            if flop_nums[0] - flop_nums[1] == 3:
                if flop_nums[0] - 1 in self.num_list and flop_nums[0] - 2 in self.num_list:
                    flopped_nut_straight_draw_flop = True

            # consider second and third nums if distance between first two are at least 4
            if flop_nums[0] - flop_nums[1] >= 4:
                if flop_nums[1] - flop_nums[2] == 1:
                    if flop_nums[1] + 1 in self.num_list and flop_nums[1] + 2 in self.num_list:
                        flopped_nut_straight_draw_flop = True
                if flop_nums[1] - flop_nums[2] == 2:
                    if flop_nums[1] - 1 in self.num_list and flop_nums[1] + 1 in self.num_list:
                        flopped_nut_straight_draw_flop = True
                if flop_nums[1] - flop_nums[2] == 3:
                    if flop_nums[1] - 1 in self.num_list and flop_nums[1] - 2 in self.num_list:
                        flopped_nut_straight_draw_flop = True

            # edge cases - see function description
            if flop_nums[0] == 12 and flop_nums[1] == 11:
                if 13 in self.num_list and 10 in self.num_list:
                    flopped_nut_straight_draw_flop = True
            if flop_nums[0] == 13 and flop_nums[1] == 11:
                if 12 in self.num_list and 10 in self.num_list:
                    flopped_nut_straight_draw_flop = True
            if flop_nums[0] == 13 and flop_nums[1] == 12:
                if 111 in self.num_list and 10 in self.num_list:
                    flopped_nut_straight_draw_flop = True

            if flop_nums == self.flop1_nums:
                flopped_nut_straight_draw_flop1 = flopped_nut_straight_draw_flop
                flopped_nut_straight_draw_flop = False
            else:
                flopped_nut_straight_draw_flop2 = flopped_nut_straight_draw_flop

        # See bottom of function description - 3 gappers between each of flop cards
        if self.flop1_nums[0] - self.flop1_nums[1] == 4 and self.flop1_nums[1] - self.flop1_nums[2] == 4:
            first_gap_nums = [self.flop1_nums[0]-1, self.flop1_nums[0]-2, self.flop1_nums[0]-3]
            second_gap_nums = [self.flop1_nums[1]-1, self.flop1_nums[1]-2, self.flop1_nums[1]-3]
            if sum(num in self.num_list for num in first_gap_nums) >= 2 and sum(num in self.num_list for num in second_gap_nums) >= 2:
                flopped_nut_straight_draw_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 4 and self.flop2_nums[1] - self.flop2_nums[2] == 4:
            first_gap_nums = [self.flop2_nums[0]-1, self.flop2_nums[0]-2, self.flop2_nums[0]-3]
            second_gap_nums = [self.flop2_nums[1]-1, self.flop2_nums[1]-2, self.flop2_nums[1]-3]
            if sum(num in self.num_list for num in first_gap_nums) >= 2 and sum(num in self.num_list for num in second_gap_nums) >= 2:
                flopped_nut_straight_draw_flop2 = True

        # Unorthodox nut straight draw; see new_bot_run4_scenario3
        # 10 9 5 on flop, and I have K Q 9 8 7; so 6 or J gives me nut straight
        if self.flop1_nums[0] - self.flop1_nums[1] == 1 and self.flop1_nums[1] - self.flop1_nums[2] >= 4 and self.flop1_nums[0] + 3 <= 14:
            if self.flop1_nums[0] + 3 in self.num_list and self.flop1_nums[0] + 2 in self.num_list and self.flop1_nums[1] - 1 in self.num_list and self.flop1_nums[1] - 2 in self.num_list:
                flopped_nut_straight_draw_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 1 and self.flop2_nums[1] - self.flop2_nums[2] >= 4 and self.flop2_nums[0] + 3 <= 14:
            if self.flop2_nums[0] + 3 in self.num_list and self.flop2_nums[0] + 2 in self.num_list and self.flop2_nums[1] - 1 in self.num_list and self.flop2_nums[1] - 2 in self.num_list:
                flopped_nut_straight_draw_flop2 = True

        if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1:
            flopped_nut_straight_draw_flop1 = False
        if self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2:
            flopped_nut_straight_draw_flop2 = False
        return flopped_nut_straight_draw_flop1, flopped_nut_straight_draw_flop2


    def inside_straight_draw_on_flop(self):
        """
        Will return True if I have any nutted inside straight draws; e.g.
        10 9 on 7 6 2;  8 makes the straight
        8 5  on 14 6 4;  7 makes the straight
        5 2 on direct above; go on, not nutted but I'll take it.
        What I wanted to avoid is the nut low, e.g. if 10 9 on board and I have 7 6;
        I'll avoid this but add all others, because the most obv straight got there, i.e. 12 11

        N.B. Adding a edge case, see bot_run8 scenario1.
        Where flop is 13, 11, 10 and I have 14 10, which is a nutted inside straight draw.
        This edge case if is there are 3 cards in [14, 13, 12, 11, 10] on the flop.
        And I have One of the missing cards, and one of the cards already on the flop; this is a nutted inside straight draw.

        IMPORTANT:
        - Nullify if straight is completed for now.
        See bot_run47_scenario6 - it gets quite complicated if straight is completed.
        Because it can be drawing to non-nut straight on a straight completed flop, and mark
        inside_straight draw as True, and this may seem like no harm, but I use inside straight
        draw to rate monster_draw if it is paired with nut flush draw, so IT NEEDS TO BE DRAWING TO THE NUTS.

        I am aware that this rules out cases where I could be drawing to the nuts with the inside straight draw,
        but too many issues where it is not drawing to the nuts but marking it as True.
        """
        if 14 in self.num_list:
            self.num_list.append(1)

        flop1_inside_straight_draw = False
        flop2_inside_straight_draw = False

        flop1_and_flop2 = [self.flop1_nums, self.flop2_nums]

        for flop_nums in flop1_and_flop2:
            if flop_nums[0] - flop_nums[1] == 1:  # 10 9, and I have 13 12, 8 7 ; for the latter I am hoping for 6 to hit nut-straight
                if flop_nums[0] + 3 in self.num_list and flop_nums[0] + 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[1] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                # Added later, if I have 13 11 it is also inside straight draw
                if flop_nums[0] + 3 in self.num_list and flop_nums[0] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 1 and flop_nums[0] - flop_nums[1] >= 4:
                if flop_nums[1] + 3 in self.num_list and flop_nums[1] + 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[2] - 1 in self.num_list and flop_nums[2] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] + 3 in self.num_list and flop_nums[1] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[0] - flop_nums[1] == 2:  # 10 8 ; I have 12 9 or 9 6 or 12 11
                if flop_nums[0] + 2 in self.num_list and flop_nums[1] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 1 in self.num_list and flop_nums[1] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] + 2 in self.num_list and flop_nums[0] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 2 and flop_nums[0] - flop_nums[1] >= 4:
                if flop_nums[1] + 2 in self.num_list and flop_nums[2] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[0] - flop_nums[1] == 3:  # 10 7, and I have 11 9 or 11 8 or 9 6 or 8 6
                if flop_nums[0] + 1 in self.num_list and flop_nums[0]-1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] + 1 in self.num_list and flop_nums[0]-2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 1 in self.num_list and flop_nums[1] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 2 in self.num_list and flop_nums[1] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 3 and flop_nums[0] - flop_nums[1] >= 4:
                if flop_nums[1] + 1 in self.num_list and flop_nums[1]-1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] + 1 in self.num_list and flop_nums[1]-2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 2 in self.num_list and flop_nums[2] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw

            if flop_nums[0] - flop_nums[1] == 4:  # K 9 and I have Q J
                if flop_nums[0] - 1 in self.num_list and flop_nums[0] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw

        # See comments of function - check for edge case
        top_five_cards = [14, 13, 12, 11, 10]
        if not flop1_inside_straight_draw:
            if all(card in top_five_cards for card in self.flop1_nums):
                missing_top_five = [card for card in top_five_cards if card not in self.flop1_nums]
                non_missing_top_five_cards = [card for card in top_five_cards if card in self.flop1_nums]
                if any(card in self.num_list for card in missing_top_five) and any(card in self.num_list for card in non_missing_top_five_cards):
                    flop1_inside_straight_draw = True
        if not flop2_inside_straight_draw:
            if all(card in top_five_cards for card in self.flop2_nums):
                missing_top_five = [card for card in top_five_cards if card not in self.flop2_nums]
                non_missing_top_five_cards = [card for card in top_five_cards if card in self.flop1_nums]
                if any(card in self.num_list for card in missing_top_five) and any(card in self.num_list for card in non_missing_top_five_cards):
                    flop2_inside_straight_draw = True

        # Edge-ish case, K Q on flop and I have A 10;
        # only do this for AKQJ10, because other wise I will be drawing to second nut straight in the general case
        if not flop1_inside_straight_draw and not self.is_straight_completed_on_flop1:
            if 13 in self.flop1_nums and 12 in self.flop1_nums:
                if 14 in self.num_list and 10 in self.num_list:
                    flop1_inside_straight_draw = True
        if not flop2_inside_straight_draw and not self.is_straight_completed_on_flop2:
            if 13 in self.flop2_nums and 12 in self.flop2_nums:
                if 14 in self.num_list and 10 in self.num_list:
                    flop2_inside_straight_draw = True

        # Nullification board paired or flush complete
        # TODO: I took out straight completed, see rr1_flop scenario3
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flop1_inside_straight_draw = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flop2_inside_straight_draw = False

        if 1 in self.num_list:
            self.num_list.remove(1)

        return flop1_inside_straight_draw, flop2_inside_straight_draw

    def two_inside_nut_straight_draws_on_flop(self):
        """Inspo: old_bot_run6_2 scenario5; I have 8 7 in hand and flop is 10 6 4; any 5 or 9 gives me nut straight"""
        two_inside_nut_straight_draws_on_flop1 = False
        two_inside_nut_straight_draws_on_flop2 = False
        if self.flop1_nums[0] - self.flop1_nums[1] == 4 and self.flop1_nums[1] - self.flop1_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop1_nums[0]-2, self.flop1_nums[0]-3]):
                two_inside_nut_straight_draws_on_flop1 = True
        if self.flop2_nums[0] - self.flop2_nums[1] == 4 and self.flop2_nums[1] - self.flop2_nums[2] == 2:
            if all(num in self.num_list for num in [self.flop2_nums[0]-2, self.flop2_nums[0]-3]):
                two_inside_nut_straight_draws_on_flop2 = True

        return two_inside_nut_straight_draws_on_flop1, two_inside_nut_straight_draws_on_flop2


    def how_nutted_is_my_flush(self):
        """Returns how nutted my flush draw is: first, second, third or baby
        Where first is the nut flush draw of course"""
        how_nutted_is_my_flush_draw_flop1 = None
        how_nutted_is_my_flush_draw_flop2 = None
        num_suit_list = list(map(list, (zip(self.num_list, self.suit_list))))

        if [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1] in num_suit_list:
            how_nutted_is_my_flush_draw_flop1 = 'first'
        elif [self.second_nut_flush_draw_nums_flop1, self.second_nut_flush_draw_suit_flop1] in num_suit_list:
            how_nutted_is_my_flush_draw_flop1 = 'second'
        elif [self.third_nut_flush_draw_nums_flop1, self.third_nut_flush_draw_suit_flop1] in num_suit_list:
            how_nutted_is_my_flush_draw_flop1 = 'third'
        elif self.flopped_any_flush_draw_flop1:
            how_nutted_is_my_flush_draw_flop1 = 'baby'
        if [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'first'
        elif [self.second_nut_flush_draw_nums_flop2, self.second_nut_flush_draw_suit_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'second'
        elif [self.third_nut_flush_draw_nums_flop2, self.third_nut_flush_draw_suit_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'third'
        elif self.flopped_any_flush_draw_flop2:
            how_nutted_is_my_flush_draw_flop2 = 'baby'

        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop1)>=2:
            how_nutted_is_my_flush_draw_flop1 = None
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop2)>=2:
            how_nutted_is_my_flush_draw_flop2 = None

        return how_nutted_is_my_flush_draw_flop1, how_nutted_is_my_flush_draw_flop2

    def flopped_nut_straight(self):
        """Returns if I have the nut straight on either flops"""
        flopped_nut_straight_flop1 = False
        flopped_nut_straight_flop2 = False
        if self.two_card_combis_that_complete_the_straight_on_flop1:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                flopped_nut_straight_flop1 = True
        if self.two_card_combis_that_complete_the_straight_on_flop2:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                flopped_nut_straight_flop2 = True
        
        # Nullify if board paired or flush completed
        flopped_nut_straight_flop1 = flopped_nut_straight_flop1 if not self.flop1_flush_board_pair_nullified_only else False
        flopped_nut_straight_flop2 = flopped_nut_straight_flop2 if not self.flop2_flush_board_pair_nullified_only else False
        return flopped_nut_straight_flop1, flopped_nut_straight_flop2

    def flopped_second_nut_straight(self):
        """Returns if I have the second nut straight on either flops"""
        flopped_second_nut_straight_flop1 = False
        flopped_second_nut_straight_flop2 = False
        if len(self.two_card_combis_that_complete_the_straight_on_flop1) >= 2:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[1]):
                flopped_second_nut_straight_flop1 = True
        if len(self.two_card_combis_that_complete_the_straight_on_flop2) >= 2:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[1]):
                flopped_second_nut_straight_flop2 = True
        return flopped_second_nut_straight_flop1, flopped_second_nut_straight_flop2

    def flopped_some_straight(self):
        """Returns if I have flopped some straight, includes second nut and nut straight"""
        # Ace is both 14 and 1, so add it here and remove at the end of function.
        if 14 in self.num_list:
            self.num_list.append(1)
        flopped_some_straight_flop1 = False
        flopped_some_straight_flop2 = False
        if self.two_card_combis_that_complete_the_straight_on_flop1:
            for combi in self.two_card_combis_that_complete_the_straight_on_flop1:
                if all(card in self.num_list for card in combi):
                    flopped_some_straight_flop1 = True
                    break
        if self.two_card_combis_that_complete_the_straight_on_flop2:
            for combi in self.two_card_combis_that_complete_the_straight_on_flop2:
                if all(card in self.num_list for card in combi):
                    flopped_some_straight_flop2 = True
                    break
        if 14 in self.num_list:
            self.num_list.remove(1)
        return flopped_some_straight_flop1, flopped_some_straight_flop2

    def any_flush_draw(self):
        """Returns True if I have ANY flush draw on the flop"""
        flush_draw_flop1 = False
        flush_draw_flop2 = False
        if self.is_flush_draw_on_flop1 and self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:
            flush_draw_flop1 = True
        if self.is_flush_draw_on_flop2 and self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2:
            flush_draw_flop2 = True
        # Nullify if board paired, flush completed
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flush_draw_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flush_draw_flop2 = False
        return flush_draw_flop1, flush_draw_flop2

    def flopped_nut_flush_blocker(self):
        flopped_nut_flush_blocker_flop1 = False
        flopped_nut_flush_blocker_flop2 = False
        if (self.nut_flush_nums_flop1, self.nut_flush_suit_flop1) in list(zip(self.num_list, self.suit_list)):
            flopped_nut_flush_blocker_flop1 = True
        if (self.nut_flush_nums_flop2, self.nut_flush_suit_flop2) in list(zip(self.num_list, self.suit_list)):
            flopped_nut_flush_blocker_flop2 = True
        return flopped_nut_flush_blocker_flop1, flopped_nut_flush_blocker_flop2

    def flopped_nut_flush_draw_blocker(self):
        flopped_nut_flush_draw_blocker_flop1 = False
        flopped_nut_flush_draw_blocker_flop2 = False
        if (self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1) in list(zip(self.num_list, self.suit_list)):
            flopped_nut_flush_draw_blocker_flop1 = True
        if (self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2) in list(zip(self.num_list, self.suit_list)):
            flopped_nut_flush_draw_blocker_flop2 = True
        return flopped_nut_flush_draw_blocker_flop1, flopped_nut_flush_draw_blocker_flop2

    def flopped_any_flush(self):
        flopped_any_flush_flop1 = False
        flopped_any_flush_flop2 = False
        if self.nut_flush_suit_flop1:
            flush_completed_suit_flop1 = self.nut_flush_suit_flop1
            if self.suit_list.count(flush_completed_suit_flop1) >= 2:
                flopped_any_flush_flop1 = True

        if self.nut_flush_suit_flop2:
            flush_completed_suit_flop2 = self.nut_flush_suit_flop2
            if self.suit_list.count(flush_completed_suit_flop2) >= 2:
                flopped_any_flush_flop2 = True

        return flopped_any_flush_flop1, flopped_any_flush_flop2

    def flopped_any_two_pair(self):
        """Returns True if I have ANY two pair on the flop"""
        flopped_two_pairs_on_flop1 = False
        flopped_two_pairs_on_flop2 = False
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        all_pairs_flop1 = set(self.num_list).intersection(set(flop1_nums))
        if len(all_pairs_flop1) >= 2:
            flopped_two_pairs_on_flop1 = True
        all_pairs_flop2 = set(self.num_list).intersection(set(flop2_nums))
        if len(all_pairs_flop2) >= 2:
            flopped_two_pairs_on_flop2 = True
        # nullifying if board paired, flush/straight completed
        # if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
        #     flopped_two_pairs_on_flop1 = False
        # if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
        #     flopped_two_pairs_on_flop2 = False
        return flopped_two_pairs_on_flop1, flopped_two_pairs_on_flop2


# x = AnalyseMyHandOnFlop()
# AnalyseMyHandOnFlop.organise_flop('whatever')

# x = FlopHelper()
