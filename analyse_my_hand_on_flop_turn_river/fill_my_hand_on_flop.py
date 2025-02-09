import logging
from collections import Counter
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


class FlopHelper:
    # Note this class can and should be used on the turn and river too!
    def __init__(self, num_list, suit_list, flop1, flop2):
        self.flop1 = flop1
        self.flop2 = flop2
        self.flop1_nums = [card[0] for card in flop1]
        self.flop2_nums = [card[0] for card in flop2]
        # self.flop1 = [[14, 'S'], [6, 'S'], [5, 'C']]
        self.num_list = num_list
        self.suit_list = suit_list

        # ANYTHING COMPLETED ON FLOP (board_pair, flush, or straight?)
        # Is the board paired on either flops
        self.is_any_board_paired_on_flop_generator = self.is_any_board_paired_on_flop()
        self.is_board_paired_on_flop1 = self.is_any_board_paired_on_flop_generator[0]
        self.high_or_low_paired_board_flop1 = self.is_any_board_paired_on_flop_generator[1]
        self.paired_num_flop1 = self.is_any_board_paired_on_flop_generator[2]
        self.is_board_paired_on_flop2 = self.is_any_board_paired_on_flop_generator[3]
        self.high_or_low_paired_board_flop2 = self.is_any_board_paired_on_flop_generator[4]
        self.paired_num_flop2 = self.is_any_board_paired_on_flop_generator[5]

        # Is there a made flush on either flops
        self.made_flush_on_flop_generator = self.made_flush_on_flop()
        self.is_flush_completed_on_flop1 = self.made_flush_on_flop_generator[0]
        self.is_flush_completed_on_flop2 = self.made_flush_on_flop_generator[1]
        self.nut_flush_nums_flop1 = self.made_flush_on_flop_generator[2]
        self.nut_flush_suit_flop1 = self.made_flush_on_flop_generator[3]
        self.nut_flush_nums_flop2 = self.made_flush_on_flop_generator[4]
        self.nut_flush_suit_flop2 = self.made_flush_on_flop_generator[5]

        # Is there a made straight on either flops
        self.made_straight_on_flop_generator = self.made_straight_on_flop()
        self.is_straight_completed_on_flop1 = self.made_straight_on_flop_generator[0]
        self.two_card_combis_that_complete_the_straight_on_flop1 = self.made_straight_on_flop_generator[1]
        self.open_or_closed_straight_flop1 = self.made_straight_on_flop_generator[2]  # open: 2,5,6  ; closed: 2 3 6
        self.is_straight_completed_on_flop2 = self.made_straight_on_flop_generator[3]
        self.two_card_combis_that_complete_the_straight_on_flop2 = self.made_straight_on_flop_generator[4]
        self.open_or_closed_straight_flop2 = self.made_straight_on_flop_generator[5]  # open: 2,5,6  ; closed: 2 3 6

        # DRAWS AVAILABLE ON FLOP (flush, wrap, straight?)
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
        # DO NOT CHANGE THE WAY WE PASS IN FLOP1 AND FLOP2 or function itself will be very long.
        self.wrap_draw_on_flop_generator = FlopHelper.wrap_draw_on_flop(self.flop1)
        self.is_wrap_draw_on_flop1 = self.wrap_draw_on_flop_generator[0]
        self.is_wrap_closed_on_flop1 = self.wrap_draw_on_flop_generator[1]
        self.three_card_wrap_combis_on_flop1 = self.wrap_draw_on_flop_generator[2]
        self.wrap_draw_on_flop_generator = FlopHelper.wrap_draw_on_flop(self.flop2)
        self.is_wrap_draw_on_flop2 = self.wrap_draw_on_flop_generator[0]
        self.is_wrap_closed_on_flop2 = self.wrap_draw_on_flop_generator[1]
        self.three_card_wrap_combis_on_flop2 = self.wrap_draw_on_flop_generator[2]

        # Is there a straight draw on either flops
        self.two_card_straight_draw_combi_flop_gen = self.two_card_straight_draw_combi_flop()
        self.two_card_straight_draw_combi_flop1 = self.two_card_straight_draw_combi_flop_gen[0]
        self.two_card_straight_draw_combi_flop2 = self.two_card_straight_draw_combi_flop_gen[1]

        # Is the flop a rainbow_board
        self.is_flop_rainbow_generator = self.is_flop_rainbow()
        self.is_flop1_rainbow = self.is_flop_rainbow_generator[0]
        self.is_flop2_rainbow = self.is_flop_rainbow_generator[1]

        # Is straight flush possible, or rather all two card straight flush combis
        # e.g. [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        self.two_card_straight_flush_on_flop_combis = self.two_card_straight_flush_combis_on_flop_generator()

        # Is dry_board; that is no flush draw or straight draw on the flop
        self.dry_flop_generator = self.dry_flop()
        self.dry_flop1 = self.dry_flop_generator[0]
        self.dry_flop2 = self.dry_flop_generator[1]

        # Nullif helper
        self.nullify_straight_flush_board_pair_generator = self.nullify_straight_flush_board_pair()
        self.flop1_straight_flush_board_paired_nullified = self.nullify_straight_flush_board_pair_generator[0]
        self.flop2_straight_flush_board_paired_nullified = self.nullify_straight_flush_board_pair_generator[1]
        self.flop1_flush_board_pair_nullified_only = self.nullify_straight_flush_board_pair_generator[2]
        self.flop2_flush_board_pair_nullified_only = self.nullify_straight_flush_board_pair_generator[3]

        # one-toned flop check; either flush draw or straight draw on flop but not both
        self.one_toned_flop_generator = self.one_toned_flop()
        self.flop1_one_toned = self.one_toned_flop_generator[0]
        self.flop2_one_toned = self.one_toned_flop_generator[1]
        self.flop_two_toned_generator = self.two_toned_check()
        self.flop1_two_toned = self.flop_two_toned_generator[0]
        self.flop2_two_toned = self.flop_two_toned_generator[1]
        
        # This is to help the wrap condition for both_flop_combination_rating_check #3
        self.wrap_condition_for_very_connected_board = self.wrap_condition_for_very_connected_board_gen()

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
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        is_flop1_paired = True if len(set(flop1_nums)) < 3 else False
        is_flop2_paired = True if len(set(flop2_nums)) < 3 else False

        if is_flop1_paired:
            high_or_low_paired_board_flop1 = 'high' if flop1_nums[0] == flop1_nums[1] else 'low'
            paired_card_flop1 = flop1_nums[0] if high_or_low_paired_board_flop1 == 'high' else flop1_nums[2]
        else:
            high_or_low_paired_board_flop1 = None
            paired_card_flop1 = None
        if is_flop2_paired:
            high_or_low_paired_board_flop2 = 'high' if flop2_nums[0] == flop2_nums[1] else 'low'
            paired_card_flop2 = flop2_nums[0] if high_or_low_paired_board_flop2 == 'high' else flop2_nums[2]
        else:
            high_or_low_paired_board_flop2 = None
            paired_card_flop2 = None

        return (is_flop1_paired, high_or_low_paired_board_flop1, paired_card_flop1, is_flop2_paired,
                high_or_low_paired_board_flop2, paired_card_flop2)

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
        return is_flush_completed_flop1, is_flush_completed_flop2, nut_flush_nums_flop1, nut_flush_suit_flop1, nut_flush_nums_flop2, nut_flush_suit_flop2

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
        """
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        all_two_card_straight_completing_combi_on_flop1 = []
        all_two_card_straight_completing_combi_on_flop2 = []
        open_or_closed_straight_flop1 = None
        open_or_closed_straight_flop2 = None

        for j in range(2):
            all_two_card_straight_completing_combi_on_flop = []
            open_or_closed_straight = None
            if j == 0:
                flop_nums = flop1_nums

            if j == 1:
                flop_nums = flop2_nums

            # check if straight completed on flop
            total_distance_of_flop_cards = 0

            total_distance_of_flop_cards += flop_nums[0] - flop_nums[1]
            total_distance_of_flop_cards += flop_nums[1] - flop_nums[2]

            # There is a made straight on flop, find the two card combinations that complete it, and determine if it's open or closed
            # case 1) one gap between each card, e.g. 9 7 5
            if flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] == 2:
                all_two_card_straight_completing_combi_on_flop.append([flop_nums[1]+1, flop_nums[2]+1])
                open_or_closed_straight = 'C'
            if flop_nums[0] == 14 and flop_nums[1] != flop_nums[2] and flop_nums[1] >= 10 and flop_nums[2] >= 10:  # edge case
                two_completing_straight_cards = []
                for i in range(10, 15):
                    if i not in flop_nums:
                        two_completing_straight_cards.append(i)
                two_completing_straight_cards = sorted(two_completing_straight_cards, reverse=True)
                all_two_card_straight_completing_combi_on_flop.append(two_completing_straight_cards)
                open_or_closed_straight = 'C'
            else:
                # case 2) no gaps between each card, e.g. 9 8 7
                if total_distance_of_flop_cards == 2:
                    if flop_nums[0] == 13:  # edge case
                        all_two_card_straight_completing_combi_on_flop.append([flop_nums[0]+1, flop_nums[2]-1])  # 14 10
                        all_two_card_straight_completing_combi_on_flop.append([flop_nums[2]-1, flop_nums[2]-2])  # 10 9
                        open_or_closed_straight = 'C'
                    else:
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
            count_of_nums_less_than_five = 0
            flop_nums_set = set(flop_nums)
            for num in flop_nums_set:
                if num <= 5:
                    count_of_nums_less_than_five += 1
            if count_of_nums_less_than_five == 2:
                if flop_nums[0] == 14 and flop_nums[1] != flop_nums[2] and flop_nums[1] <= 5 and flop_nums[2] <= 5:
                    two_card_straight_making_combi = sorted([i for i in range(1,6) if i != 1 and i != flop_nums[1] and i !=flop_nums[2]], reverse=True)
                    all_two_card_straight_completing_combi_on_flop.append(two_card_straight_making_combi)
                    open_or_closed_straight = 'O'

            if j == 0:
                all_two_card_straight_completing_combi_on_flop1 = all_two_card_straight_completing_combi_on_flop
                open_or_closed_straight_flop1 = open_or_closed_straight
            elif j == 1:
                all_two_card_straight_completing_combi_on_flop2 = all_two_card_straight_completing_combi_on_flop
                open_or_closed_straight_flop2 = open_or_closed_straight

        # Nullification, if flush on board (board can't be paired if straight is possible)
        if self.is_flush_completed_on_flop1:
            # all_two_card_straight_completing_combi_on_flop1 = []  using this in straight_flush so don't set it to []
            open_or_closed_straight_flop1 = None
        if self.is_flush_completed_on_flop2:
            # all_two_card_straight_completing_combi_on_flop2 = []
            open_or_closed_straight_flop2 = None

        is_straight_completed_on_flop1 = True if all_two_card_straight_completing_combi_on_flop1 else False
        is_straight_completed_on_flop2 = True if all_two_card_straight_completing_combi_on_flop2 else False

        return is_straight_completed_on_flop1, all_two_card_straight_completing_combi_on_flop1, open_or_closed_straight_flop1, is_straight_completed_on_flop2, all_two_card_straight_completing_combi_on_flop2, open_or_closed_straight_flop2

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
        if not self.is_flush_completed_on_flop1 and not self.is_board_paired_on_flop1 and len(set(flop1_suit)) == 2:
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

        if not self.is_flush_completed_on_flop2 and not self.is_board_paired_on_flop2 and len(set(flop2_suit)) == 2:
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

        return is_flush_draw_flop1, nut_flush_draw_nums_flop1, nut_flush_draw_suit_flop1, is_flush_draw_flop2, nut_flush_draw_nums_flop2, nut_flush_draw_suit_flop2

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

    @staticmethod
    def wrap_draw_on_flop(flop):
        """
        This function will return
        1) True if there is a wrap draw on the flop.
        2) if the wrap is closed
        3) a list of all the three_card_wrap_combis_on_flop.
        For example, flop_nums= 12 6 5 then this returns [9, 8, 7], [8, 7, 4], [7, 4, 3], [4, 3, 2].

        There is only a wrap draw if there is a two gapper between two of the cards, e.g. 10 9 2.
        Or if there is a three gapper between two cards and no gap between other cards.
        I'll call the latter closed wrap, it is easier to deal with.

        Note that I will only be strict on the second/third card wrap where the gap between
        the first and second card needs to be a certain amount apart so there is no made straight
        already on the flop.
        But for wraps between first two cards, I won't make this condition for second and third
        card, because even if straight completed, there is higher wrap that I want to capture.
        And I can always nullify in the flopped_wrap_draw function.
        """
        # Nullify wrap if board paired or flush completed
        flop_suit = [card[1] for card in flop]
        if len(set(flop_suit)) == 1:
            # Flush completed already, no flush draw
            return False, None, []
        flop_nums = [card[0] for card in flop]
        if len(set(flop_nums)) < 3:
            return False, None, []

        flop_nums = [card[0] for card in flop]
        closed_wrap = True
        three_card_wrap_combis_on_flop = []

        # 12 8 2 or 12 6 2 - three gappers
        if flop_nums[0] - flop_nums[1] == 4:
            three_card_wrap_combis_on_flop.append([flop_nums[0]-1, flop_nums[0]-2, flop_nums[0]-3])
        if flop_nums[1] - flop_nums[2] == 4:
            three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[1]-2, flop_nums[1]-3])

        # 10 7 2 - third card must be lowe than 6, otherwise made straight is on board - two gappers
        if flop_nums[0] - flop_nums[1] == 3:
            if not flop_nums[0] == 14:
                three_card_wrap_combis_on_flop.append([flop_nums[0]+1, flop_nums[0]-1, flop_nums[0]-2])
                three_card_wrap_combis_on_flop.append([flop_nums[0]-1, flop_nums[0]-2, flop_nums[1]-1])
            else:
                # edge case, if first card on flop is 14, we can't wrap higher than it
                three_card_wrap_combis_on_flop.append([flop_nums[0]-1, flop_nums[0]-2, flop_nums[1]-1])
        # 13 7 4
        if flop_nums[1] - flop_nums[2] == 3 and flop_nums[0] - flop_nums[1] > 1:
            # no edge case here, because if flop_nums[1] == 14, then the first two card, 14, are paired...
            three_card_wrap_combis_on_flop.append([flop_nums[1]+1, flop_nums[1]-1, flop_nums[1]-2])
            three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[1]-2, flop_nums[2]-1])
            closed_wrap = False

        # 13 11 8 or 12 7 5; one gapper
        if flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] > 2:
            if flop_nums[0] == 14:
                three_card_wrap_combis_on_flop.append([flop_nums[0]-1, flop_nums[1]-1, flop_nums[1]-2])
            else:
                three_card_wrap_combis_on_flop.append([flop_nums[0]+2, flop_nums[0]+1, flop_nums[0]-1])
                three_card_wrap_combis_on_flop.append([flop_nums[0]+1, flop_nums[0]-1, flop_nums[1]-1])
                three_card_wrap_combis_on_flop.append([flop_nums[0]-1, flop_nums[1]-1, flop_nums[1]-2])

        if flop_nums[1] - flop_nums[2] == 2 and flop_nums[0] - flop_nums[1] > 2:
            three_card_wrap_combis_on_flop.append([flop_nums[1]+2, flop_nums[1]+1, flop_nums[1]-1])
            three_card_wrap_combis_on_flop.append([flop_nums[1]+1, flop_nums[1]-1, flop_nums[2]-1])
            three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[2]-1, flop_nums[2]-2])

        # 10 9 2 - the third card must be lower than 6, otherwise made straight is on board
        if flop_nums[0] - flop_nums[1] == 1:
            if flop_nums[0] == 14:  # 14 13 2
                three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[1]-2, flop_nums[1]-3])
            elif flop_nums[0] == 13:  # 13 12 2
                three_card_wrap_combis_on_flop.append([flop_nums[0]+1, flop_nums[1]-1, flop_nums[1]-2])
                three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[1]-2, flop_nums[1]-3])
            else:
                three_card_wrap_combis_on_flop.append([flop_nums[0]+3, flop_nums[0]+2, flop_nums[0]+1])
                three_card_wrap_combis_on_flop.append([flop_nums[0]+2, flop_nums[0]+1, flop_nums[1]-1])
                three_card_wrap_combis_on_flop.append([flop_nums[0]+1, flop_nums[1]-1, flop_nums[1]-2])
                three_card_wrap_combis_on_flop.append([flop_nums[1]-1, flop_nums[1]-2, flop_nums[1]-3])
        # 13 8 7 - first two cards must have difference of at least 4, otherwise made straight is on board
        if flop_nums[0] - flop_nums[1] > 3 and flop_nums[1] - flop_nums[2] == 1:
            # no edge case here - I've checked, flop_nums[1] cannot be 14 or 13
            three_card_wrap_combis_on_flop.append([flop_nums[1]+3, flop_nums[1]+2, flop_nums[1]+1])
            three_card_wrap_combis_on_flop.append([flop_nums[1]+2, flop_nums[1]+1, flop_nums[2]-1])
            three_card_wrap_combis_on_flop.append([flop_nums[1]+1, flop_nums[2]-1, flop_nums[2]-2])
            three_card_wrap_combis_on_flop.append([flop_nums[2]-1, flop_nums[2]-2, flop_nums[2]-3])

        # removing any duplicate three card combis in three_card_wrap_combis_on_flop
        three_card_wrap_combis_on_flop = set(tuple(three_card_combo) for three_card_combo in three_card_wrap_combis_on_flop)
        three_card_wrap_combis_on_flop = [list(three_card_combo) for three_card_combo in three_card_wrap_combis_on_flop]

        # Sorting wrap in order of nuttiness, I rate higher wraps higher, so the order does matter!
        three_card_wrap_combis_on_flop = sorted(three_card_wrap_combis_on_flop, key=lambda x: x[0], reverse=True)

        if not three_card_wrap_combis_on_flop:
            return False, None, []
        return True, closed_wrap, three_card_wrap_combis_on_flop

    def two_card_straight_draw_combi_flop(self):
        """
        This function will simply return a list of all the two card straight draw combis.

        The way to check is to make sure there is at most two gaps between each card and also enough gap between
        the last card so that a made straight is not possible.
        
        NOTE: MAYBE TO DO: 
        - in places I reference this function or its attributes to decide if I have a straight 
        draw, and rely on it nullifying if board paired or straight complete. 
        But don't do it, remove those references, the nullification should be done in 
        did_straight_complete, and if board paired or flush complete, nullify there. 
        
        The only thing this function should do is return all straight draw two card combis. 
        
        The reason is that if board paired my straight draw might be good, and same with if straight is complete, 
        if no one has it, my straight draw may be good. 
        Only way to tell is how people play, which is NOT dealt in this function.
        """
        two_card_flop1_straight_draw_combis = []
        two_card_flop2_straight_draw_combis = []
        for pos, num in enumerate(self.flop1_nums):
            if pos <= 1:  # second last card is in position 2
                if num - self.flop1_nums[pos + 1] == 1:  # 10 9
                    if num + 2 not in self.flop1_nums and num + 1 not in self.flop1_nums:  # 12 11
                        two_card_flop1_straight_draw_combis.append([num + 2, num + 1])
                    if num + 1 not in self.flop1_nums and self.flop1_nums[pos + 1] - 1 not in self.flop1_nums:  # 11 8
                        two_card_flop1_straight_draw_combis.append([num + 1, self.flop1_nums[pos + 1] - 1])
                    if self.flop1_nums[pos + 1] - 1 not in self.flop1_nums and self.flop1_nums[
                        pos + 1] - 2 not in self.flop1_nums:  # 8 7
                        two_card_flop1_straight_draw_combis.append(
                            [self.flop1_nums[pos + 1] - 1, self.flop1_nums[pos + 1] - 2])
                elif num - self.flop1_nums[pos + 1] == 2:  # 10 8
                    if num + 1 not in self.flop1_nums and num - 1 not in self.flop1_nums:  # 11 9
                        two_card_flop1_straight_draw_combis.append([num + 1, num - 1])
                    if num - 1 not in self.flop1_nums and self.flop1_nums[pos + 1] - 1 not in self.flop1_nums:  # 9 8
                        two_card_flop1_straight_draw_combis.append([num - 1, self.flop1_nums[pos + 1] - 1])
                elif num - self.flop1_nums[pos + 1] == 2:  # 10 7
                    if num - 1 not in self.flop1_nums and num - 2 not in self.flop1_nums:  # 9 8
                        two_card_flop1_straight_draw_combis.append([num - 1, num - 2])

        for pos, num in enumerate(self.flop2_nums):
            if pos <=1:  # second last card is in position 2
                if num - self.flop2_nums[pos + 1] == 1:  # 10 9
                    if num + 2 not in self.flop2_nums and num + 1 not in self.flop2_nums:  # 12 11
                        two_card_flop2_straight_draw_combis.append([num + 2, num + 1])
                    if num + 1 not in self.flop2_nums and self.flop2_nums[pos + 1] - 1 not in self.flop2_nums:  # 11 8
                        two_card_flop2_straight_draw_combis.append([num + 1, self.flop2_nums[pos + 1] - 1])
                    if self.flop2_nums[pos + 1] - 1 not in self.flop2_nums and self.flop2_nums[
                        pos + 1] - 2 not in self.flop2_nums:  # 8 7
                        two_card_flop2_straight_draw_combis.append(
                            [self.flop2_nums[pos + 1] - 1, self.flop2_nums[pos + 1] - 2])
                elif num - self.flop2_nums[pos + 1] == 2:  # 10 8
                    if num + 1 not in self.flop2_nums and num - 1 not in self.flop2_nums:  # 11 9
                        two_card_flop2_straight_draw_combis.append([num + 1, num - 1])
                    if num - 1 not in self.flop2_nums and self.flop2_nums[pos + 1] - 1 not in self.flop2_nums:  # 9 8
                        two_card_flop2_straight_draw_combis.append([num - 1, self.flop2_nums[pos + 1] - 1])
                elif num - self.flop2_nums[pos + 1] == 2:  # 10 7
                    if num - 1 not in self.flop2_nums and num - 2 not in self.flop2_nums:  # 9 8
                        two_card_flop2_straight_draw_combis.append([num - 1, num - 2])
        # Remove any combis where num is > 14 or < 1
        valid_nums_range = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]
        final_two_card_flop1_straight_draw_combis = []
        final_two_card_flop2_straight_draw_combis = []
        for combi in two_card_flop1_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_flop1_straight_draw_combis.append(combi)
        for combi in two_card_flop2_straight_draw_combis:
            if all(num in valid_nums_range for num in combi):
                final_two_card_flop2_straight_draw_combis.append(combi)
        
        # DO NOT nullify, see flopped_any_straight_draw_on_straight_completed_flop
        # I consider straight draws even if straight completed.
        # JUST MAKE SURE WHEN I RATE STRAIGHT COMPLETED I NULLIFY THERE. e.g. in flopped_nut_straight_...
        return final_two_card_flop1_straight_draw_combis, final_two_card_flop2_straight_draw_combis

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
        flop1_is_dry = True if not self.two_card_straight_draw_combi_flop1 and not self.is_flush_draw_on_flop1 and not self.is_board_paired_on_flop1 else False
        flop2_is_dry = True if not self.two_card_straight_draw_combi_flop2 and not self.is_flush_draw_on_flop2 and not self.is_board_paired_on_flop2 else False
        return flop1_is_dry, flop2_is_dry

    def one_toned_flop(self):
        """Returns True if the board is one toned.
        N.B. One toned flush is intuitive.
        For one-toned straight if two or less gap then it is True.
        BUT for two-toned, the straight needs to be one gap or less,
        two gap I won't count it."""
        flop1_one_toned = False
        flop2_one_toned = False
        if (self.is_flush_draw_on_flop1 and not self.two_card_straight_draw_combi_flop1) or (not self.is_flush_draw_on_flop1 and self.two_card_straight_draw_combi_flop1) or \
                (not self.is_flush_draw_on_flop1 and not self.two_card_straight_draw_combi_flop1):
            flop1_one_toned = True
        if (self.is_flush_draw_on_flop2 and not self.two_card_straight_draw_combi_flop2) or (not self.is_flush_draw_on_flop2 and self.two_card_straight_draw_combi_flop2) or \
                (not self.is_flush_draw_on_flop2 and not self.two_card_straight_draw_combi_flop2):
            flop2_one_toned = True

        # Nullify
        flop1_one_toned = False if self.flop1_straight_flush_board_paired_nullified else flop1_one_toned
        flop2_one_toned = False if self.flop2_straight_flush_board_paired_nullified else flop2_one_toned
        return flop1_one_toned, flop2_one_toned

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
    
    def wrap_condition_for_very_connected_board_gen(self):
        """This is to help check the wrap condition for both_flop_combination_rating_check # 3

        It is to check if I have:
        Nut wrap on one board, and the same cards make ANY sort of open-ended straight draw on the other board, Or any wrap on other board (or two cards of the wrap)

        For now, I'll just check the first two flop cards, maybe later can check second and third flop cards.
        Because it can be dominated if I use second and third cards.
        """

        # Nullification- flush or board pair or straight completed on EITHER flops
        if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1 or self.is_straight_completed_on_flop1 or \
                self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2 or self.is_straight_completed_on_flop2:
            return False

        if self.three_card_wrap_combis_on_flop1:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                nut_wrap_nums_flop1 = self.three_card_wrap_combis_on_flop1[0]
                if self.two_card_straight_draw_combi_flop2:
                    for combi in self.two_card_straight_draw_combi_flop2:
                        if all(card in nut_wrap_nums_flop1 for card in combi) and all(card in self.num_list for card in combi):
                            return True
                if self.three_card_wrap_combis_on_flop2:
                    for combi in self.three_card_wrap_combis_on_flop2:
                        count_of_num_in_both_wraps = 0
                        for num in combi:
                            if num in nut_wrap_nums_flop1:
                                count_of_num_in_both_wraps += 1
                        if count_of_num_in_both_wraps >= 2 and all(card in self.num_list for card in combi):
                            return True

        if self.three_card_wrap_combis_on_flop2:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]):
                nut_wrap_nums_flop2 = self.three_card_wrap_combis_on_flop2[0]
                if self.two_card_straight_draw_combi_flop1:
                    for combi in self.two_card_straight_draw_combi_flop1:
                        if all(card in nut_wrap_nums_flop2 for card in combi) and all(card in self.num_list for card in combi):
                            return True
                if self.three_card_wrap_combis_on_flop1:
                    for combi in self.three_card_wrap_combis_on_flop1:
                        count_of_num_in_both_wraps = 0
                        for num in combi:
                            if num in nut_wrap_nums_flop2:
                                count_of_num_in_both_wraps += 1
                        if count_of_num_in_both_wraps >= 2 and all(card in self.num_list for card in combi):
                            return True
        return False


class FillHandOnFlop(FlopHelper):

    def __init__(self, num_list, suit_list, flop1, flop2, my_position, extra_information):
        # As a learning point, the order of the below matters; if you use an attribute in a function before
        # the attribute was initialised, you will of course get an error.
        FlopHelper.__init__(self, num_list, suit_list, flop1, flop2)
        self.num_list = num_list
        self.suit_list = suit_list
        self.flop1 = flop1
        self.flop2 = flop2
        self.my_position = my_position

        self.flop1_nums = [card[0] for card in self.flop1]
        self.flop2_nums = [card[0] for card in self.flop2]

        # Nothing completed helper function
        self.nothing_completed_flop1 = True if (not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1) else False
        self.nothing_completed_flop2 = True if (not self.is_board_paired_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_straight_completed_on_flop2) else False

        self.any_straight_or_wrap_draw_in_my_hand_generator = self.any_straight_or_wrap_draw_in_my_hand()
        self.flopped_any_straight_draw_flop1 = self.any_straight_or_wrap_draw_in_my_hand_generator[0]
        self.flopped_any_straight_draw_flop2 = self.any_straight_or_wrap_draw_in_my_hand_generator[1]
        self.flopped_any_wrap_draw_flop1 = self.any_straight_or_wrap_draw_in_my_hand_generator[2]
        self.flopped_any_wrap_draw_flop2 = self.any_straight_or_wrap_draw_in_my_hand_generator[3]
        self.flopped_any_straight_or_wrap_draw_flop1 = True if self.flopped_any_straight_draw_flop1 or self.flopped_any_wrap_draw_flop1 else False
        self.flopped_any_straight_or_wrap_draw_flop2 = True if self.flopped_any_straight_draw_flop2 or self.flopped_any_wrap_draw_flop2 else False

        # Nut straight draw(s)
        # See comments of below funcion - not worth making the distinction between nutted and non-nutted straight draws.
        # self.flopped_nut_straight_draws_generator = self.flopped_nut_straight_draws()

        # Inside straight draw
        self.inside_straight_draw_on_flop_gen = self.inside_straight_draw_on_flop()
        self.flopped_inside_straight_draw_on_flop1 = self.inside_straight_draw_on_flop_gen[0]
        self.flopped_inside_straight_draw_on_flop2 = self.inside_straight_draw_on_flop_gen[1]

        self.list_of_nums_pairs_in_my_hand = self.paired_nums_in_my_hand()

        # Overpair helper, check if I have an overpair to the board
        self.overpair_on_flop_generator = self.overpair_on_flop()
        self.overpair_on_flop1 = self.overpair_on_flop_generator[0]
        self.overpair_on_flop2 = self.overpair_on_flop_generator[1]

        self.over_pair_non_completed_flop_generator = self.over_pair_non_completed_flop()
        self.over_pair_non_completed_flop1 = self.over_pair_non_completed_flop_generator[0]
        self.over_pair_non_completed_flop2 = self.over_pair_non_completed_flop_generator[1]

        # Helper for something weak; pair of aces on one toned board
        self.flopped_pair_of_aces_one_toned_or_dry_flop_gen = self.flopped_pair_of_aces_one_toned_or_dry_flop()
        self.flopped_pair_of_aces_one_toned_or_dry_flop1 = self.flopped_pair_of_aces_one_toned_or_dry_flop_gen[0]
        self.flopped_pair_of_aces_one_toned_or_dry_flop2 = self.flopped_pair_of_aces_one_toned_or_dry_flop_gen[1]

        # Helper functions
        self.flopped_nut_flush_draw_generator = self.helper_flopped_nut_flush_draw()
        self.flopped_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[0]
        self.flopped_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[1]
        self.flopped_second_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[2]
        self.flopped_second_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[3]

        self.flopped_set_generator = self.helper_set_checker()
        self.flopped_what_set_flop1 = self.flopped_set_generator[0]
        self.flopped_what_set_flop2 = self.flopped_set_generator[1]

        self.any_flush_draw_generator = self.any_flush_draw()
        self.flopped_any_flush_draw_flop1 = self.any_flush_draw_generator[0]
        self.flopped_any_flush_draw_flop2 = self.any_flush_draw_generator[1]
        # Nullify any flush draw if we have nut flush draw - I took away this nullification, not sure why we would want to

        # Flopped any flush
        self.flopped_any_flush_flop_generator = self.flopped_any_flush()
        self.flopped_any_flush_flop1 = self.flopped_any_flush_flop_generator[0]
        self.flopped_any_flush_flop2 = self.flopped_any_flush_flop_generator[1]

        self.flopped_any_two_pair_generator = self.flopped_any_two_pair()
        self.flopped_any_two_pair_flop1 = self.flopped_any_two_pair_generator[0]
        self.flopped_any_two_pair_flop2 = self.flopped_any_two_pair_generator[1]

        # Two pair helper, don't move it further down because the block just below this references this
        self.top_two_pair_generator = self.top_two_pair()
        self.flopped_top_two_pair_on_flop1 = self.top_two_pair_generator[0]
        self.flopped_top_two_pair_on_flop2 = self.top_two_pair_generator[1]
        self.top_two_pair_cards_flop1 = self.top_two_pair_generator[2]
        self.top_two_pair_cards_flop2 = self.top_two_pair_generator[3]
        self.flopped_two_pair_with_top_pair_gen = self.flopped_two_pair_with_top_pair()
        self.flopped_two_pair_with_top_pair_flop1 = self.flopped_two_pair_with_top_pair_gen[0]
        self.flopped_two_pair_with_top_pair_flop2 = self.flopped_two_pair_with_top_pair_gen[1]

        # Detects f I have second or third made flush or a baby flush
        self.how_nutted_is_my_flush_generator = self.how_nutted_is_my_flush()
        self.how_nutted_is_my_flush_flop1 = self.how_nutted_is_my_flush_generator[0]
        self.how_nutted_is_my_flush_flop2 = self.how_nutted_is_my_flush_generator[1]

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

        # If I have nut flush draw (same suit) on both boards
        self.nut_flush_draw_both_flops_generator = self.nut_flush_draw_both_flops()
        self.same_nut_flush_draw_on_both_flop1_and_flop2 = self.nut_flush_draw_both_flops_generator

        # AKQJ10 wrap helper
        self.AKQJ10_wrap_generator = self.AKQJ10_wrap()
        self.AKQJ10_wrap_on_rainbow_flop1_board = self.AKQJ10_wrap_generator[0]
        self.AKQJ10_wrap_on_rainbow_flop2_board = self.AKQJ10_wrap_generator[1]
        self.AKQJ10_wrap_with_flush_redraw_flop1 = self.AKQJ10_wrap_generator[2]
        self.AKQJ10_wrap_with_flush_redraw_flop2 = self.AKQJ10_wrap_generator[3]

        # trips helper
        self.trips_checker_generator = self.trips_checker()
        self.flopped_trips_tcp_three_more_overcards_flop1 = self.trips_checker_generator[0]
        self.flopped_trips_tcp_three_more_overcards_flop2 = self.trips_checker_generator[1]
        self.flopped_trips_tcp_less_than_three_more_overcards_flop1 = self.trips_checker_generator[2]
        self.flopped_trips_tcp_less_than_three_more_overcards_flop2 = self.trips_checker_generator[3]
        self.flopped_non_top_card_paired_trips_three_more_overcards_flop1 = self.trips_checker_generator[4]
        self.flopped_non_top_card_paired_trips_three_more_overcards_flop2 = self.trips_checker_generator[5]
        self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop1 = self.trips_checker_generator[6]
        self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop2 = self.trips_checker_generator[7]

        # Rating trips 6 made - move down here so nothing crashes
        self.flopped_trips_flop1 = True if (
                self.flopped_trips_tcp_three_more_overcards_flop1 or self.flopped_trips_tcp_less_than_three_more_overcards_flop1 or self.flopped_non_top_card_paired_trips_three_more_overcards_flop1 or self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop1) else False
        self.flopped_trips_flop2 = True if (
                self.flopped_trips_tcp_three_more_overcards_flop2 or self.flopped_trips_tcp_less_than_three_more_overcards_flop2 or self.flopped_non_top_card_paired_trips_three_more_overcards_flop2 or self.flopped_non_top_card_paired_trips_less_than_three_overcards_flop2) else False

        # Wrap draw helper (N.B. If I have nut wrap I nullify non-nut wrap below)
        self.flopped_nut_wrap_on_flop_generator = self.flopped_nut_wrap_on_rainbow_board()
        self.flopped_nut_wrap_on_rainbow_board_flop1 = self.flopped_nut_wrap_on_flop_generator[0]
        self.flopped_nut_wrap_on_rainbow_board_flop2 = self.flopped_nut_wrap_on_flop_generator[1]
        self.flopped_nut_wrap_on_any_flop1 = True if (self.flopped_nut_wrap_on_flop_generator[0] or self.flopped_nut_wrap_on_flop_generator[2]) else False
        self.flopped_nut_wrap_on_any_flop2 = True if (self.flopped_nut_wrap_on_flop_generator[1] or self.flopped_nut_wrap_on_flop_generator[3]) else False
        # Nut flush draw helper 
        self.nut_flush_draw_generator = self.nut_flush_draw()
        # Top set nothing completed helper
        self.top_set_no_made_flush_straight_generator = self.top_set_no_made_flush_straight_checker()
        self.flopped_top_set_no_made_flush_straight_flop1 = self.top_set_no_made_flush_straight_generator[0]
        self.flopped_top_set_no_made_flush_straight_flop2 = self.top_set_no_made_flush_straight_generator[1]
        self.flopped_top_set_dry_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.dry_flop1 else False
        self.flopped_top_set_dry_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.dry_flop2 else False

        self.flopped_top_set_one_toned_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.flop1_one_toned else False
        self.flopped_top_set_one_toned_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.flop2_one_toned else False

        self.top_set_two_toned_flop1 = True if self.flopped_top_set_no_made_flush_straight_flop1 and self.flop1_two_toned else False
        self.top_set_two_toned_flop2 = True if self.flopped_top_set_no_made_flush_straight_flop2 and self.flop2_two_toned else False

        # Top set / any set with nut flush draw
        self.flopped_top_or_any_set_nut_flush_draw_generator = self.flopped_top_or_any_set_nut_flush_draw()
        self.flopped_top_set_nut_flush_draw_flop1 = self.flopped_top_or_any_set_nut_flush_draw_generator[0]
        self.flopped_top_set_nut_flush_draw_flop2 = self.flopped_top_or_any_set_nut_flush_draw_generator[1]
        self.flopped_any_set_nut_flush_draw_flop1 = self.flopped_top_or_any_set_nut_flush_draw_generator[2]
        self.flopped_any_set_nut_flush_draw_flop2 = self.flopped_top_or_any_set_nut_flush_draw_generator[3]

        # underhouse helper
        self.flopped_underhouse_generator = self.flopped_under_house()
        self.flopped_underhouse_flop1 = self.flopped_underhouse_generator[0]
        self.flopped_underhouse_flop2 = self.flopped_underhouse_generator[1]

        # nut house helper
        self.nut_house_on_flop_generator = self.check_nut_house_on_flop()
        self.nut_house_on_flop1 = self.nut_house_on_flop_generator[0]
        self.nut_house_on_flop2 = self.nut_house_on_flop_generator[1]

        # nut house with overhouse avail
        self.flopped_house_with_overhouse_avail_generator = self.flopped_house_with_overhouse_avail()
        self.flopped_house_with_overhouse_avail_flop1 = self.flopped_house_with_overhouse_avail_generator[0]
        self.flopped_house_with_overhouse_avail_flop2 = self.flopped_house_with_overhouse_avail_generator[1]

        # top two pair dry flop helper
        self.top_two_pair_on_dry_flop_gen = self.top_two_pair_on_dry_flop()
        self.top_two_pair_on_dry_flop1 = self.top_two_pair_on_dry_flop_gen[0]
        self.top_two_pair_on_dry_flop2 = self.top_two_pair_on_dry_flop_gen[1]

        ################# WHAT DO I HAVE ##################
        # WEAK DRAW
        # 1) any wrap non-rainbow   2) open ended straight draw rainbow and non-rainbow 
        # 3) nut flush draw         4) any straight/wrap + any flush draw
        self.flopped_nut_wrap_on_non_rainbow_board_flop1 = self.flopped_nut_wrap_on_flop_generator[2]
        self.flopped_nut_wrap_on_non_rainbow_board_flop2 = self.flopped_nut_wrap_on_flop_generator[3]

        self.open_ended_straight_flop1_non_rainbow = self.any_straight_or_wrap_draw_in_my_hand_generator[0]
        self.open_ended_straight_flop2_non_rainbow = self.any_straight_or_wrap_draw_in_my_hand_generator[1]
        
        self.nut_flush_draw_flop1 = self.nut_flush_draw_generator[0]
        self.nut_flush_draw_flop2 = self.nut_flush_draw_generator[1]

        self.any_wrap_flopped_any_flush_draw_flop1 = True if self.flopped_any_flush_draw_flop1 and self.flopped_any_straight_or_wrap_draw_flop1 else False
        self.any_wrap_flopped_any_flush_draw_flop2 = True if self.flopped_any_flush_draw_flop2 and self.flopped_any_straight_or_wrap_draw_flop2 else False

        self.set_on_made_straight_flop_generator = self.set_on_made_straight_flop()
        self.flopped_any_set_on_made_straight_flop1 = self.set_on_made_straight_flop_generator[2]
        self.flopped_any_set_on_made_straight_flop2 = self.set_on_made_straight_flop_generator[3]

        self.flopped_any_flush_inside_straight_flop_gen = self.flopped_any_flush_inside_straight_flop()
        self.flopped_any_flush_with_inside_straight_flop1 = self.flopped_any_flush_inside_straight_flop_gen[0]
        self.flopped_any_flush_with_inside_straight_flop2 = self.flopped_any_flush_inside_straight_flop_gen[1]
        
        # Special case - straight draw on straight completed flop
        self.flopped_any_straight_draw_on_straight_completed_flop_gen = self.flopped_any_straight_draw_on_straight_completed_flop()
        self.flopped_any_straight_draw_straight_completed_flop1 = self.flopped_any_straight_draw_on_straight_completed_flop_gen[0]
        self.flopped_any_straight_draw_straight_completed_flop2 = self.flopped_any_straight_draw_on_straight_completed_flop_gen[1]

        # Inside straight draw + overpair
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen = self.flopped_inside_straight_draw_and_overpair_one_toned_flop()
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop1 = self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen[0]
        self.flopped_inside_straight_draw_and_overpair_one_toned_flop2 = self.flopped_inside_straight_draw_and_overpair_one_toned_flop_gen[1]

        # STRONG DRAW
        # 1) any wrap rainbow   2) AKQJ10 wrap
        # 3) nut flush draw & two pair with top pair
        self.flopped_any_wrap_on_rainbow_board_flop1 = self.flopped_nut_wrap_on_flop_generator[4]
        self.flopped_any_wrap_on_rainbow_board_flop2 = self.flopped_nut_wrap_on_flop_generator[5]
        
        self.AKQJ10_wrap_flop1 = self.AKQJ10_wrap_generator[4]
        self.AKQJ10_wrap_flop2 = self.AKQJ10_wrap_generator[5]
        
        self.nut_flush_draw_two_pair_with_top_pair_flop1 = True if self.nut_flush_draw_flop1 and self.flopped_two_pair_with_top_pair_flop1 else False
        self.nut_flush_draw_two_pair_with_top_pair_flop2 = True if self.nut_flush_draw_flop2 and self.flopped_two_pair_with_top_pair_flop2 else False

        # top set on made straight board
        self.flopped_top_set_on_made_straight_flop1 = self.set_on_made_straight_flop_generator[0]
        self.flopped_top_set_on_made_straight_flop2 = self.set_on_made_straight_flop_generator[1]

        # Second nut flush draw and straight draw
        self.flopped_second_nut_flush_draw_and_straight_draw_flop1 = True if self.flopped_second_nut_flush_draw_flop1 and self.flopped_any_straight_draw_flop1 else False
        self.flopped_second_nut_flush_draw_and_straight_draw_flop2 = True if self.flopped_second_nut_flush_draw_flop2 and self.flopped_any_straight_draw_flop2 else False

        self.flopped_flush_and_wrap_above_ten_gen = self.flopped_flush_and_wrap_above_ten()
        self.flopped_flush_and_wrap_above_ten_flop1 = self.flopped_flush_and_wrap_above_ten_gen[0]
        self.flopped_flush_and_wrap_above_ten_flop2 = self.flopped_flush_and_wrap_above_ten_gen[1]

        # MADE_HAND_WONT_CHANGE
        # 1) overhouse  2) nut flush  3) quads  4) straight flush
        # 5) Nut house not shared
        self.overhouse_check_on_flop_generator = self.over_house_check()
        self.overhouse_on_flop1 = self.overhouse_check_on_flop_generator[0]
        self.overhouse_on_flop2 = self.overhouse_check_on_flop_generator[1]

        self.nut_flush_check_on_flop_generator = self.nut_flush_check()
        self.flopped_nut_flush_on_flop1 = self.nut_flush_check_on_flop_generator[0]
        self.flopped_nut_flush_on_flop2 = self.nut_flush_check_on_flop_generator[1]

        self.quads_check_generator = self.quads_checker()
        self.flopped_quads_flop1 = self.quads_check_generator[0]
        self.flopped_quads_flop2 = self.quads_check_generator[1]

        self.flopped_straight_flush_on_either_flops = self.straight_flush()

        self.nut_house_not_shared_generator = self.nut_house_not_shared()
        self.nut_house_not_shared_flop1 = self.nut_house_not_shared_generator[0]
        self.nut_house_not_shared_flop2 = self.nut_house_not_shared_generator[1]
        self.trips_tcp_not_shared_flop_generator = self.trips_tcp_not_shared_flop()
        self.trips_tcp_not_shared_flop1 = self.trips_tcp_not_shared_flop_generator[0]
        self.trips_tcp_not_shared_flop2 = self.trips_tcp_not_shared_flop_generator[1]

        # MADE_HAND_UNLIKELY_TO_CHANGE
        # 1) nut straight with house flush redraw
        # 2) nut straight with higher straight redraw on rainbow board
        # 3) nut AKQJ10 straight rainbow
        # 4) nut flush draw + top set  5) AKQJ10 straight non rainbow with house redraw
        # 6) nut straight on closed rainbow board
        # 7) top set nut wrap on any board  8) any set nut wrap rainbow board
        self.flopped_nut_straight_with_house_or_flush_redraw_generator = self.flopped_nut_straight_with_house_or_flush_redraw()
        self.flopped_nut_straight_with_house_or_flush_redraw_flop1 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[0]
        self.flopped_nut_straight_with_house_or_flush_redraw_flop2 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[1]

        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop()
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[0]
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[1]

        self.nut_straight_with_AKQJ10_generator = self.nut_straight_with_AKQJ10()
        self.nut_straight_with_AKQJ10_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[0]
        self.nut_straight_with_AKQJ10_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[1]
        self.nut_straight_with_AKQJ10_non_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[2]
        self.nut_straight_with_AKQJ10_non_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[3]

        self.nut_flush_draw_any_set_generator = self.nut_flush_draw_any_set()
        self.nut_flush_draw_top_set_flop1 = self.nut_flush_draw_any_set_generator[0]
        self.nut_flush_draw_top_set_flop2 = self.nut_flush_draw_any_set_generator[1]

        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw()
        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1 = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator[0]
        self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2 = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_generator[1]

        self.nut_straight_on_closed_rainbow_board_generator = self.nut_straight_on_closed_rainbow_board()
        self.nut_straight_on_closed_rainbow_board_flop1 = self.nut_straight_on_closed_rainbow_board_generator[0]
        self.nut_straight_on_closed_rainbow_board_flop2 = self.nut_straight_on_closed_rainbow_board_generator[1]

        self.flopped_top_set_nut_wrap_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.flopped_nut_wrap_on_any_flop1 else False
        self.flopped_top_set_nut_wrap_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.flopped_nut_wrap_on_any_flop2 else False

        self.flopped_any_set_nut_wrap_rainbow_flop1 = True if self.flopped_what_set_flop1 and self.flopped_nut_wrap_on_any_flop1 else False
        self.flopped_any_set_nut_wrap_rainbow_flop2 = True if self.flopped_what_set_flop2 and self.flopped_nut_wrap_on_any_flop2 else False

        # MADE_HAND_VULNERABLE
        # 1) nut closed straight on non-rainbow flop
        # 2) nut AKQJ10 straight on non-rainbow flop
        # 3) botom/middle set and nut wrap non-rainbow flop
        # 4) nut straight on non-rainbow flop or OPEN straight but NOT both
        # 5) any set with nut flush draw
        self.nut_straight_closed_non_rainbow_flop_no_flush_redraw_generator = self.nut_straight_closed_non_rainbow_flop_no_flush_redraw()
        self.nut_straight_closed_non_rainbow_flop1_no_flush_redraw = self.nut_straight_closed_non_rainbow_flop_no_flush_redraw_generator[0]
        self.nut_straight_closed_non_rainbow_flop2_no_flush_redraw = self.nut_straight_closed_non_rainbow_flop_no_flush_redraw_generator[1]

        self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw()
        self.nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator[0]
        self.nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw = self.nut_AKQJ10_straight_non_rainbow_flop_no_flush_redraw_generator[1]
        
        # middle or bottom set with nut wrap non-rainbow board
        self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop1 = True if self.flopped_what_set_flop1 in (
            'middle', 'bottom') and self.flopped_nut_wrap_on_any_flop1 and self.is_flush_draw_on_flop1 else False
        self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop2 = True if self.flopped_what_set_flop2 in (
            'middle', 'bottom') and self.flopped_nut_wrap_on_any_flop2 and self.is_flush_draw_on_flop2 else False
        
        # nut straight on non-rainbow or OPEN straight; but not both (if both then straight is very weak)
        self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen = self.flopped_nut_straight_on_open_or_non_rainbow_flop()
        self.flopped_nut_straight_on_open_or_non_rainbow_flop1 = self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen[0]
        self.flopped_nut_straight_on_open_or_non_rainbow_flop2 = self.flopped_nut_straight_on_open_or_non_rainbow_flop_gen[1]

        self.nut_flush_draw_any_set_flop1 = self.nut_flush_draw_any_set_generator[2]
        self.nut_flush_draw_any_set_flop2 = self.nut_flush_draw_any_set_generator[3]

        # MADE BUT POTENTIALLY DOMINATED HANDS
        # 1) any set with nothing completed
        # 2) top two pair with nut flush draw
        # 3) two pair ace king nothing completed and not three bet pre_flop by others
        # 4) top two pair or two pair with top pair & AKQJ10 wrap

        self.flopped_any_set_nothing_completed_flop_generator = self.flopped_any_set_nothing_completed_flop()
        self.flopped_any_set_nothing_completed_flop1 = self.flopped_any_set_nothing_completed_flop_generator[0]
        self.flopped_any_set_nothing_completed_flop2 = self.flopped_any_set_nothing_completed_flop_generator[1]

        self.flopped_top_two_pair_with_nut_flush_draw_generator = self.flopped_top_two_pair_with_nut_flush_draw()
        self.flopped_top_two_pair_with_nut_flush_draw_flop1 = self.flopped_top_two_pair_with_nut_flush_draw_generator[0]
        self.flopped_top_two_pair_with_nut_flush_draw_flop2 = self.flopped_top_two_pair_with_nut_flush_draw_generator[1]

        self.two_pair_ace_king_no_three_bet_pre_flop_generator = self.two_pair_ace_king_no_three_bet_pre_flop(extra_information)
        self.two_pair_ace_king_no_three_bet_pre_flop1 = self.two_pair_ace_king_no_three_bet_pre_flop_generator[0]
        self.two_pair_ace_king_no_three_bet_pre_flop2 = self.two_pair_ace_king_no_three_bet_pre_flop_generator[1]

        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator = self.wrap_top_two_pair_or_two_pair_with_top_pair()
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator[0]
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_generator[1]

        self.top_two_pair_above_ten_generator = self.top_two_pair_above_ten()
        self.flopped_top_two_pair_above_ten_flop1 = self.top_two_pair_above_ten_generator[0]
        self.flopped_top_two_pair_above_ten_flop2 = self.top_two_pair_above_ten_generator[1]

        self.top_two_pair_with_ace_or_king_one_toned_flop_gen = self.top_two_pair_with_ace_or_king_one_toned_flop()
        self.top_two_pair_with_ace_or_king_one_toned_flop1 = self.top_two_pair_with_ace_or_king_one_toned_flop_gen[0]
        self.top_two_pair_with_ace_or_king_one_toned_flop2 = self.top_two_pair_with_ace_or_king_one_toned_flop_gen[1]

        self.any_set_on_dry_flop_gen = self.any_set_on_dry_flop()
        self.any_set_on_dry_flop1 = self.any_set_on_dry_flop_gen[0]
        self.any_set_on_dry_flop2 = self.any_set_on_dry_flop_gen[1]

        self.any_set_on_one_toned_flop_gen = self.any_set_on_one_toned_flop()
        self.any_set_on_one_toned_flop1 = self.any_set_on_one_toned_flop_gen[0]
        self.any_set_on_one_toned_flop2 = self.any_set_on_one_toned_flop_gen[1]

        # MONSTER DRAW
        # 1) nut flush draw any wrap or straight draw
        # 2) nut flush draw and nut wrap draw
        # 3) nut flush draw and nut straight draw
        self.nut_flush_draw_any_wrap_generator = self.nut_flush_draw_any_wrap_or_straight()
        self.flopped_nut_flush_draw_any_wrap_flop1 = self.nut_flush_draw_any_wrap_generator[0]
        self.flopped_nut_flush_draw_any_wrap_flop2 = self.nut_flush_draw_any_wrap_generator[1]

        self.nut_flush_nut_wrap_generator = self.nut_flush_nut_wrap_draw()
        self.nut_flush_nut_wrap_flop1 = self.nut_flush_nut_wrap_generator[0]
        self.nut_flush_nut_wrap_flop2 = self.nut_flush_nut_wrap_generator[1]

        self.nut_flush_draw_and_open_ended_straight_generator = self.nut_flush_draw_and_open_ended_straight()
        self.nut_flush_draw_and_open_ended_straight_flop1 = self.nut_flush_draw_and_open_ended_straight_generator[0]
        self.nut_flush_draw_and_open_ended_straight_flop2 = self.nut_flush_draw_and_open_ended_straight_generator[1]

        self.AKQJ10_wrap_nut_flush_draw_generator = self.AKQJ10_wrap_nut_flush_draw()
        self.AKQJ10_wrap_nut_flush_draw_flop1 = self.AKQJ10_wrap_nut_flush_draw_generator[0]
        self.AKQJ10_wrap_nut_flush_draw_flop2 = self.AKQJ10_wrap_nut_flush_draw_generator[1]

        self.nut_flush_draw_inside_straight_draw_flop_generator = self.nut_flush_draw_inside_straight_draw_flop()
        self.nut_flush_draw_inside_straight_draw_flop1 = self.nut_flush_draw_inside_straight_draw_flop_generator[0]
        self.nut_flush_draw_inside_straight_draw_flop2 = self.nut_flush_draw_inside_straight_draw_flop_generator[1]

    def my_hand_ratings_on_both_flops(self, extra_information):
        hand_ratings_flop1_made = dict()
        hand_ratings_flop2_made = dict()
        hand_ratings_flop1_draw = dict()
        hand_ratings_flop2_draw = dict()

        hand_ratings_flop1_made['made_hand_wont_change'] = dict()
        hand_ratings_flop1_made['made_hand_unlikely_to_change'] = dict()
        hand_ratings_flop1_made['made_nuts_but_vulnerable'] = dict()
        hand_ratings_flop1_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_flop1_draw['monster_draw'] = dict()
        hand_ratings_flop1_draw['weak_draw'] = dict()
        hand_ratings_flop1_draw['strong_draw'] = dict()

        hand_ratings_flop2_made['made_hand_wont_change'] = dict()
        hand_ratings_flop2_made['made_hand_unlikely_to_change'] = dict()
        hand_ratings_flop2_made['made_nuts_but_vulnerable'] = dict()
        hand_ratings_flop2_made['made_hand_but_pot_dominated'] = dict()
        hand_ratings_flop2_draw['monster_draw'] = dict()
        hand_ratings_flop2_draw['weak_draw'] = dict()
        hand_ratings_flop2_draw['strong_draw'] = dict()

        # WEAK DRAW
        # flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_nut_wrap_on_non_rainbow_board_flop1'] = self.flopped_nut_wrap_on_non_rainbow_board_flop1
        hand_ratings_flop1_draw['weak_draw']['open_ended_straight_flop1_non_rainbow'] = self.open_ended_straight_flop1_non_rainbow
        hand_ratings_flop1_draw['weak_draw']['nut_flush_draw_flop1'] = self.nut_flush_draw_flop1
        hand_ratings_flop1_draw['weak_draw']['any_wrap_flopped_any_flush_draw_flop1'] = self.any_wrap_flopped_any_flush_draw_flop1
        hand_ratings_flop1_draw['weak_draw']['any_set_on_made_straight_flop1'] = self.flopped_any_set_on_made_straight_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_any_flush_with_inside_straight_flop1'] = self.flopped_any_flush_with_inside_straight_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_any_straight_draw_straight_completed_flop1'] = self.flopped_any_straight_draw_straight_completed_flop1
        hand_ratings_flop1_draw['weak_draw']['flopped_inside_straight_draw_and_overpair_one_toned_flop1'] = self.flopped_inside_straight_draw_and_overpair_one_toned_flop1
        # flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_nut_wrap_on_non_rainbow_board_flop2'] = self.flopped_nut_wrap_on_non_rainbow_board_flop2
        hand_ratings_flop2_draw['weak_draw']['open_ended_straight_flop2_non_rainbow'] = self.open_ended_straight_flop2_non_rainbow
        hand_ratings_flop2_draw['weak_draw']['nut_flush_draw_flop2'] = self.nut_flush_draw_flop2
        hand_ratings_flop2_draw['weak_draw']['any_wrap_flopped_any_flush_draw_flop2'] = self.any_wrap_flopped_any_flush_draw_flop2
        hand_ratings_flop2_draw['weak_draw']['any_set_on_made_straight_flop2'] = self.flopped_any_set_on_made_straight_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_any_flush_with_inside_straight_flop2'] = self.flopped_any_flush_with_inside_straight_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_any_straight_draw_straight_completed_flop2'] = self.flopped_any_straight_draw_straight_completed_flop2
        hand_ratings_flop2_draw['weak_draw']['flopped_inside_straight_draw_and_overpair_one_toned_flop2'] = self.flopped_inside_straight_draw_and_overpair_one_toned_flop2
        # STRONG DRAW
        # flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_any_wrap_on_rainbow_board_flop1'] = self.flopped_any_wrap_on_rainbow_board_flop1
        hand_ratings_flop1_draw['strong_draw']['AKQJ10_wrap_flop1'] = self.AKQJ10_wrap_flop1
        hand_ratings_flop1_draw['strong_draw']['nut_flush_draw_two_pair_with_top_pair_flop1'] = self.nut_flush_draw_two_pair_with_top_pair_flop1
        hand_ratings_flop1_draw['strong_draw']['top_set_on_made_straight_flop1'] = self.flopped_top_set_on_made_straight_flop1
        hand_ratings_flop1_draw['strong_draw']['flopped_second_nut_flush_draw_and_straight_flop1'] = self.flopped_second_nut_flush_draw_and_straight_draw_flop1
        #  scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet
        hand_ratings_flop1_draw['strong_draw']['flopped_flush_and_wrap_above_ten_flop1'] = self.flopped_flush_and_wrap_above_ten_flop1

        # flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_any_wrap_on_rainbow_board_flop2'] = self.flopped_any_wrap_on_rainbow_board_flop2
        hand_ratings_flop2_draw['strong_draw']['AKQJ10_wrap_flop2'] = self.AKQJ10_wrap_flop2
        hand_ratings_flop2_draw['strong_draw']['nut_flush_draw_two_pair_with_top_pair_flop2'] = self.nut_flush_draw_two_pair_with_top_pair_flop2
        hand_ratings_flop2_draw['strong_draw']['top_set_on_made_straight_flop2'] = self.flopped_top_set_on_made_straight_flop2
        hand_ratings_flop2_draw['strong_draw']['flopped_second_nut_flush_draw_and_straight_flop2'] = self.flopped_second_nut_flush_draw_and_straight_draw_flop2
        #  scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet
        hand_ratings_flop2_draw['strong_draw']['flopped_flush_and_wrap_above_ten_flop2'] = self.flopped_flush_and_wrap_above_ten_flop2
        # breakpoint()
        # MADE HAND WON'T CHANGE
        # flop1
        hand_ratings_flop1_made['made_hand_wont_change']['overhouse_on_flop1'] = self.overhouse_on_flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_nut_flush_on_flop1'] = self.flopped_nut_flush_on_flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_quads_flop1'] = self.flopped_quads_flop1
        hand_ratings_flop1_made['made_hand_wont_change']['flopped_straight_flush_on_either_flops'] = self.flopped_straight_flush_on_either_flops
        hand_ratings_flop1_made['made_hand_wont_change']['nut_house_not_shared_flop1'] = self.nut_house_not_shared_flop1
        # flop2
        hand_ratings_flop2_made['made_hand_wont_change']['overhouse_on_flop2'] = self.overhouse_on_flop2
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_nut_flush_on_flop2'] = self.flopped_nut_flush_on_flop2
        hand_ratings_flop2_made['made_hand_wont_change']['flopped_quads_flop2'] = self.flopped_quads_flop2
        hand_ratings_flop2_made['made_hand_wont_change']['nut_house_not_shared_flop2'] = self.nut_house_not_shared_flop2
        # MADE HAND UNLIKELY TO CHANGE
        # flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_dry_flop1'] = self.flopped_top_set_dry_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_one_toned_flop1'] = self.flopped_top_set_one_toned_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_house_or_flush_redraw_flop1'] = self.flopped_nut_straight_with_house_or_flush_redraw_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1'] = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_house_on_flop1'] = self.nut_house_on_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_rainbow_flop1'] = self.nut_straight_with_AKQJ10_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_flush_draw_top_set_flop1'] = self.nut_flush_draw_top_set_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1'] = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['nut_straight_on_closed_rainbow_board_flop1'] = self.nut_straight_on_closed_rainbow_board_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_nut_wrap_flop1'] = self.flopped_top_set_nut_wrap_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_any_set_nut_wrap_rainbow_flop1'] = self.flopped_any_set_nut_wrap_rainbow_flop1
        hand_ratings_flop1_made['made_hand_unlikely_to_change']['flopped_top_set_nut_flush_draw_flop1'] = self.flopped_top_set_nut_flush_draw_flop1
        # flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_dry_flop2'] = self.flopped_top_set_dry_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_one_toned_flop2'] = self.flopped_top_set_one_toned_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_house_or_flush_redraw_flop2'] = self.flopped_nut_straight_with_house_or_flush_redraw_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2'] = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_house_on_flop2'] = self.nut_house_on_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_rainbow_flop2'] = self.nut_straight_with_AKQJ10_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_flush_draw_top_set_flop2'] = self.nut_flush_draw_top_set_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2'] = self.nut_straight_with_AKQJ10_non_rainbow_house_redraw_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['nut_straight_on_closed_rainbow_board_flop2'] = self.nut_straight_on_closed_rainbow_board_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_nut_wrap_flop2'] = self.flopped_top_set_nut_wrap_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_any_set_nut_wrap_rainbow_flop2'] = self.flopped_any_set_nut_wrap_rainbow_flop2
        hand_ratings_flop2_made['made_hand_unlikely_to_change']['flopped_top_set_nut_flush_draw_flop2'] = self.flopped_top_set_nut_flush_draw_flop2
        # MADE HAND VULNERABLE
        # flop1
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['top_set_two_toned_flop1'] = self.top_set_two_toned_flop1
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['nut_straight_closed_non_rainbow_flop1_no_flush_redraw'] = self.nut_straight_closed_non_rainbow_flop1_no_flush_redraw
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw'] = self.nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['flopped_house_with_overhouse_avail_flop1'] = self.flopped_house_with_overhouse_avail_flop1
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['flopped_non_top_set_nut_wrap_non_rainbow_board_flop1'] = self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop1
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['flopped_nut_straight_on_open_or_non_rainbow_flop1'] = self.flopped_nut_straight_on_open_or_non_rainbow_flop1
        hand_ratings_flop1_made['made_nuts_but_vulnerable']['nut_flush_draw_any_set_flop1'] = self.nut_flush_draw_any_set_flop1
        # flop2
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['top_set_two_toned_flop2'] = self.top_set_two_toned_flop2
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['nut_straight_closed_non_rainbow_flop2_no_flush_redraw'] = self.nut_straight_closed_non_rainbow_flop2_no_flush_redraw
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw'] = self.nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['flopped_house_with_overhouse_avail_flop2'] = self.flopped_house_with_overhouse_avail_flop2
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['flopped_non_top_set_nut_wrap_non_rainbow_board_flop2'] = self.flopped_non_top_set_nut_wrap_non_rainbow_board_flop2
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['flopped_nut_straight_on_open_or_non_rainbow_flop2'] = self.flopped_nut_straight_on_open_or_non_rainbow_flop2
        hand_ratings_flop2_made['made_nuts_but_vulnerable']['nut_flush_draw_any_set_flop2'] = self.nut_flush_draw_any_set_flop2
        # MADE HAND BUT POTENTIALLY DOMINATED
        # flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_set_nothing_completed_flop1'] = self.flopped_any_set_nothing_completed_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_with_nut_flush_draw_flop1'] = self.flopped_top_two_pair_with_nut_flush_draw_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['two_pair_ace_king_no_three_bet_pre_flop1'] = self.two_pair_ace_king_no_three_bet_pre_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1'] = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_flop1'] = self.flopped_top_two_pair_above_ten_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['top_two_pair_with_ace_or_king_one_toned_flop1'] = self.top_two_pair_with_ace_or_king_one_toned_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['any_set_on_dry_flop1'] = self.any_set_on_dry_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['any_set_on_one_toned_flop1'] = self.any_set_on_one_toned_flop1
        hand_ratings_flop1_made['made_hand_but_pot_dominated']['flopped_any_straight_flop1'] = self.flopped_some_straight_flop1
        # flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_set_nothing_completed_flop2'] = self.flopped_any_set_nothing_completed_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_with_nut_flush_draw_flop2'] = self.flopped_top_two_pair_with_nut_flush_draw_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['two_pair_ace_king_no_three_bet_pre_flop2'] = self.two_pair_ace_king_no_three_bet_pre_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2'] = self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_top_two_pair_above_ten_flop2'] = self.flopped_top_two_pair_above_ten_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['top_two_pair_with_ace_or_king_one_toned_flop2'] = self.top_two_pair_with_ace_or_king_one_toned_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['any_set_on_dry_flop2'] = self.any_set_on_dry_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['any_set_on_one_toned_flop2'] = self.any_set_on_one_toned_flop2
        hand_ratings_flop2_made['made_hand_but_pot_dominated']['flopped_any_straight_flop2'] = self.flopped_some_straight_flop2
        # MONSTER DRAW
        # flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_flush_draw_any_wrap_flop1'] = self.flopped_nut_flush_draw_any_wrap_flop1
        hand_ratings_flop1_draw['monster_draw']['nut_flush_nut_wrap_flop1'] = self.nut_flush_nut_wrap_flop1
        hand_ratings_flop1_draw['monster_draw']['nut_flush_draw_and_open_ended_straight_flop1'] = self.nut_flush_draw_and_open_ended_straight_flop1
        hand_ratings_flop1_draw['monster_draw']['AKQJ10_wrap_nut_flush_draw_flop1'] = self.AKQJ10_wrap_nut_flush_draw_flop1
        hand_ratings_flop1_draw['monster_draw']['nut_flush_draw_any_set_flop1'] = self.nut_flush_draw_any_set_flop1
        hand_ratings_flop1_draw['monster_draw']['nut_flush_draw_inside_straight_draw_flop1'] = self.nut_flush_draw_inside_straight_draw_flop1
        hand_ratings_flop1_draw['monster_draw']['flopped_nut_wrap_on_rainbow_board_flop1'] = self.flopped_nut_wrap_on_rainbow_board_flop1
        # breakpoint()
        # flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_flush_draw_any_wrap_flop2'] = self.flopped_nut_flush_draw_any_wrap_flop2
        hand_ratings_flop2_draw['monster_draw']['nut_flush_nut_wrap_flop2'] = self.nut_flush_nut_wrap_flop2
        hand_ratings_flop2_draw['monster_draw']['nut_flush_draw_and_open_ended_straight_flop2'] = self.nut_flush_draw_and_open_ended_straight_flop2
        hand_ratings_flop2_draw['monster_draw']['AKQJ10_wrap_nut_flush_draw_flop2'] = self.AKQJ10_wrap_nut_flush_draw_flop2
        hand_ratings_flop2_draw['monster_draw']['nut_flush_draw_any_set_flop2'] = self.nut_flush_draw_any_set_flop2
        hand_ratings_flop2_draw['monster_draw']['nut_flush_draw_inside_straight_draw_flop2'] = self.nut_flush_draw_inside_straight_draw_flop2
        hand_ratings_flop2_draw['monster_draw']['flopped_nut_wrap_on_rainbow_board_flop2'] = self.flopped_nut_wrap_on_rainbow_board_flop2

        # summary of what I hit on turn
        hand_ratings_flop1_summary = dict()
        hand_ratings_flop2_summary = dict()
        # need to check if below loop is correct
        hand_ratings_flop1_summary['made_hand_wont_change'] = True if any([card for card in hand_ratings_flop1_made['made_hand_wont_change'].values()]) else False
        hand_ratings_flop1_summary['made_hand_unlikely_to_change'] = True if any([card for card in hand_ratings_flop1_made['made_hand_unlikely_to_change'].values()]) else False
        hand_ratings_flop1_summary['made_nuts_but_vulnerable'] = True if any([card for card in hand_ratings_flop1_made['made_nuts_but_vulnerable'].values()]) else False
        hand_ratings_flop1_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_flop1_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_flop1_summary['monster_draw'] = True if any([card for card in hand_ratings_flop1_draw['monster_draw'].values()]) else False
        hand_ratings_flop1_summary['weak_draw'] = True if any([card for card in hand_ratings_flop1_draw['weak_draw'].values()]) else False
        hand_ratings_flop1_summary['strong_draw'] = True if any([card for card in hand_ratings_flop1_draw['strong_draw'].values()]) else False

        hand_ratings_flop2_summary['made_hand_wont_change'] = True if any([card for card in hand_ratings_flop2_made['made_hand_wont_change'].values()]) else False
        hand_ratings_flop2_summary['made_hand_unlikely_to_change'] = True if any([card for card in hand_ratings_flop2_made['made_hand_unlikely_to_change'].values()]) else False
        hand_ratings_flop2_summary['made_nuts_but_vulnerable'] = True if any([card for card in hand_ratings_flop2_made['made_nuts_but_vulnerable'].values()]) else False
        hand_ratings_flop2_summary['made_hand_but_pot_dominated'] = True if any([card for card in hand_ratings_flop2_made['made_hand_but_pot_dominated'].values()]) else False
        hand_ratings_flop2_summary['monster_draw'] = True if any([card for card in hand_ratings_flop2_draw['monster_draw'].values()]) else False
        hand_ratings_flop2_summary['weak_draw'] = True if any([card for card in hand_ratings_flop2_draw['weak_draw'].values()]) else False
        hand_ratings_flop2_summary['strong_draw'] = True if any([card for card in hand_ratings_flop2_draw['strong_draw'].values()]) else False

        print(f'hand_ratings_flop1_summary looks like: {hand_ratings_flop1_summary}')
        logger.info(f'hand_ratings_flop1_summary looks like: {hand_ratings_flop1_summary}')
        print(f'hand_ratings_flop2_summary looks like: {hand_ratings_flop2_summary}')
        logger.info(f'hand_ratings_flop2_summary looks like: {hand_ratings_flop2_summary}')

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

    def helper_flopped_nut_flush_draw(self):
        num_suit_list = list(map(list,zip(self.num_list, self.suit_list)))
        flopped_nut_flush_draw_flop1 = True if [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1] in num_suit_list else False
        flopped_nut_flush_draw_flop2 = True if [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2] in num_suit_list else False
        flopped_second_nut_flush_draw_flop1 = True if [self.second_nut_flush_draw_nums_flop1, self.second_nut_flush_draw_suit_flop1] in num_suit_list else False
        flopped_second_nut_flush_draw_flop2 = True if [self.second_nut_flush_draw_nums_flop2, self.second_nut_flush_draw_suit_flop2] in num_suit_list else False

        # check I have the flush draw!
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >=2:
            flopped_nut_flush_draw_flop1 = False
            flopped_second_nut_flush_draw_flop1 = False
        # check I have the flush draw!
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >=2:
            flopped_nut_flush_draw_flop2 = False
            flopped_second_nut_flush_draw_flop2 = False
        return flopped_nut_flush_draw_flop1, flopped_nut_flush_draw_flop2, flopped_second_nut_flush_draw_flop1, flopped_second_nut_flush_draw_flop2

    def helper_set_checker(self):
        """
        This function will return what set we have on the flop: top, middle, bottom, None.
        It will do this for both flops.

        Can assume that no card is paired otherwise it is already considered in the 'houses' - so no worries here.
        """
        flopped_what_set_flop1 = None
        flopped_what_set_flop2 = None
        if self.num_list.count(self.flop1_nums[0]) >= 2:
            flopped_what_set_flop1 = 'top'
        elif self.num_list.count(self.flop1_nums[1]) >= 2:
            flopped_what_set_flop1 = 'middle'
        elif self.num_list.count(self.flop1_nums[2]) >= 2:
            flopped_what_set_flop1 = 'bottom'
        if self.num_list.count(self.flop2_nums[0]) >= 2:
            flopped_what_set_flop2 = 'top'
        elif self.num_list.count(self.flop2_nums[1]) >= 2:
            flopped_what_set_flop2 = 'middle'
        elif self.num_list.count(self.flop2_nums[2]) >= 2:
            flopped_what_set_flop2 = 'bottom'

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

        return flopped_what_set_flop1, flopped_what_set_flop2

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
        This is only possible if we have a 'high' paired board, e.g. 10 10 4
        """
        flopped_nut_house_on_flop1 = False
        flopped_nut_house_on_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'high':
            if self.flop1_nums[1] in self.num_list and self.flop1_nums[2] in self.num_list:
                flopped_nut_house_on_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high':
            if self.flop2_nums[1] in self.num_list and self.flop2_nums[2] in self.num_list:
                flopped_nut_house_on_flop2 = True
        # e.g. 10 5 5, and I have 10,5 in my hand and there is a 10 on other flop,
        # this means I have the nuts!
        if self.high_or_low_paired_board_flop1 == 'low':
            if self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list:
                if self.flop1_nums[1] in self.flop2_nums:
                    flopped_nut_house_on_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'low':
            if self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list:
                if self.flop2_nums[1] in self.flop1_nums:
                    flopped_nut_house_on_flop2 = True
        return flopped_nut_house_on_flop1, flopped_nut_house_on_flop2

    def nut_flush_draw_any_set(self):
        nut_flush_draw_top_set_flop1 = True if self.nut_flush_draw_flop1 and self.flopped_what_set_flop1 == 'top' else False
        nut_flush_draw_top_set_flop2 = True if self.nut_flush_draw_flop2 and self.flopped_what_set_flop2 == 'top' else False
        nut_flush_draw_any_set_flop1 = True if self.nut_flush_draw_flop1 and self.flopped_what_set_flop1 else False
        nut_flush_draw_any_set_flop2 = True if self.nut_flush_draw_flop2 and self.flopped_what_set_flop2 else False
        return nut_flush_draw_top_set_flop1, nut_flush_draw_top_set_flop2, nut_flush_draw_any_set_flop1, nut_flush_draw_any_set_flop2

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
        if self.flopped_what_set_flop1:
            if not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1:
                flopped_any_set_flop1_nothing_completed = True
        if self.flopped_what_set_flop2:
            if not self.is_board_paired_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_straight_completed_on_flop2:
                flopped_any_set_flop2_nothing_completed = True
        return flopped_any_set_flop1_nothing_completed, flopped_any_set_flop2_nothing_completed

    def flopped_top_two_pair_with_nut_flush_draw(self):
        flopped_top_two_pair_with_nut_flush_draw_flop1 = False
        flopped_top_two_pair_with_nut_flush_draw_flop2 = False
        if self.flopped_top_two_pair_on_flop1 and self.flopped_nut_flush_draw_flop1:
            flopped_top_two_pair_with_nut_flush_draw_flop1 = True
        if self.flopped_top_two_pair_on_flop2 and self.flopped_nut_flush_draw_flop2:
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

    def flopped_house_with_overhouse_avail(self):
        """
        e.g. flop: 10 4 4 and I have a 10 and a 4 in my hand.
        """
        flopped_house_with_overhouse_avail_flop1 = True if self.high_or_low_paired_board_flop1 == 'low' and \
            all(card in self.num_list for card in (self.flop1_nums[0], self.flop1_nums[1])) else False
        flopped_house_with_overhouse_avail_flop2 = True if self.high_or_low_paired_board_flop2 == 'low' and \
            all(card in self.num_list for card in (self.flop2_nums[0], self.flop2_nums[1])) else False
        return flopped_house_with_overhouse_avail_flop1, flopped_house_with_overhouse_avail_flop2

    def set_on_made_straight_flop(self):
        flopped_top_set_on_made_straight_flop1 = True if self.flopped_what_set_flop1 == 'top' and self.is_straight_completed_on_flop1 else False
        flopped_top_set_on_made_straight_flop2 = True if self.flopped_what_set_flop2 == 'top' and self.is_straight_completed_on_flop2 else False
        flopped_any_set_on_made_straight_flop1 = True if self.flopped_what_set_flop1 and self.is_straight_completed_on_flop1 else False
        flopped_any_set_on_made_straight_flop2 = True if self.flopped_what_set_flop2 and self.is_straight_completed_on_flop2 else False
        return flopped_top_set_on_made_straight_flop1, flopped_top_set_on_made_straight_flop2, flopped_any_set_on_made_straight_flop1, flopped_any_set_on_made_straight_flop2

    def flopped_any_flush_inside_straight_flop(self):
        flopped_any_flush_with_inside_straight_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flopped_any_flush_draw_flop1 else False
        flopped_any_flush_with_inside_straight_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flopped_any_flush_draw_flop2 else False
        return flopped_any_flush_with_inside_straight_flop1, flopped_any_flush_with_inside_straight_flop2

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

    def flopped_nut_wrap_on_rainbow_board(self):
        """
        N.B. On any given flop, where there is a wrap draw there is only one nut wrap combination.
        And it is the first item in the list:  self.three_card_wrap_combis_on_flop
        """
        flopped_nut_wrap_on_rainbow_board_flop1 = False
        flopped_nut_wrap_on_rainbow_board_flop2 = False
        flopped_nut_wrap_on_non_rainbow_board_flop1 = False
        flopped_nut_wrap_on_non_rainbow_board_flop2 = False
        flopped_any_wrap_on_rainbow_board_flop1 = False
        flopped_any_wrap_on_rainbow_board_flop2 = False

        if self.three_card_wrap_combis_on_flop1:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                if self.is_flop1_rainbow:
                    flopped_nut_wrap_on_rainbow_board_flop1 = True
                else:
                    flopped_nut_wrap_on_non_rainbow_board_flop1 = True
            elif len(self.three_card_wrap_combis_on_flop1) >= 2:
                for three_card_comb in self.three_card_wrap_combis_on_flop1:
                    if all(card in self.num_list for card in three_card_comb):
                        flopped_any_wrap_on_rainbow_board_flop1 = True
            elif all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                     flopped_any_wrap_on_rainbow_board_flop1 = True
        if self.three_card_wrap_combis_on_flop2:
            if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]):
                if self.is_flop2_rainbow:
                    flopped_nut_wrap_on_rainbow_board_flop2 = True
                else:
                    flopped_nut_wrap_on_non_rainbow_board_flop2 = True
            elif len(self.three_card_wrap_combis_on_flop2) >= 2:
                for three_card_comb in self.three_card_wrap_combis_on_flop2:
                    if all(card in self.num_list for card in three_card_comb):
                        flopped_any_wrap_on_rainbow_board_flop2 = True

        if not self.is_flop1_rainbow:
            flopped_nut_wrap_on_rainbow_board_flop1 = False
            flopped_nut_wrap_on_non_rainbow_board_flop1 = False
            flopped_any_wrap_on_rainbow_board_flop1 = False
        if not self.is_flop2_rainbow:
            flopped_nut_wrap_on_rainbow_board_flop2 = False
            flopped_nut_wrap_on_non_rainbow_board_flop2 = False
            flopped_any_wrap_on_rainbow_board_flop2 = False

        return flopped_nut_wrap_on_rainbow_board_flop1, flopped_nut_wrap_on_rainbow_board_flop2, \
               flopped_nut_wrap_on_non_rainbow_board_flop1, flopped_nut_wrap_on_non_rainbow_board_flop2, \
               flopped_any_wrap_on_rainbow_board_flop1, flopped_any_wrap_on_rainbow_board_flop2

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

    def nut_flush_draw_both_flops(self):
        """
        Returns True if I have the nut flush draw on both boards and neither board is paired.
        N.B. The nut flush suit must be the same on both boards.

        I will nullify at the end of the function to make sure no board is paired.
        """
        same_nut_flush_draw_on_both_boards_in_my_hand = False
        if [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1] == [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2]:
            for num,suit in zip(self.num_list, self.suit_list):
                if [num, suit] == [self.nut_flush_draw_nums_on_flop1, self.nut_flush_draw_suit_on_flop1]:  # check nut flush card is in my hand
                    if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:  # check I do have the flush draw
                        same_nut_flush_draw_on_both_boards_in_my_hand = True

        # Nullify if either boards are paired
        if self.is_board_paired_on_flop1 or self.is_board_paired_on_flop2:
            same_nut_flush_draw_on_both_boards_in_my_hand = False

        return same_nut_flush_draw_on_both_boards_in_my_hand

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
        if self.high_or_low_paired_board_flop1 == 'high' and self.nut_house_on_flop1:
            if self.flop1_nums[0] in self.flop2_nums:
                flopped_nut_house_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high' and self.nut_house_on_flop2:
            if self.flop2_nums[0] in self.flop1_nums:
                flopped_nut_house_not_shared_flop2 = True
        return flopped_nut_house_not_shared_flop1, flopped_nut_house_not_shared_flop2

    def trips_tcp_not_shared_flop(self):
        """Returns True if I have top card paired trips that is non-shared as the other trips card
        is on the other flop.
        e.g. 10 10 7 is on one flop and i have 10 in my hand, and the other 10 is on other flop
        BUT I DO NOT HAVE THE 7."""
        trips_tcp_not_shared_flop1 = False
        trips_tcp_not_shared_flop2 = False
        if self.high_or_low_paired_board_flop1 == 'high' and self.flopped_trips_flop1 and not self.nut_house_on_flop1:
            # NOT having the nut house, implies I have trips only**
            if self.flop1_nums[0] in self.flop2_nums:
                trips_tcp_not_shared_flop1 = True
        if self.high_or_low_paired_board_flop2 == 'high' and self.flopped_trips_flop2 and not self.nut_house_on_flop2:
            if self.flop2_nums[0] in self.flop1_nums:
                trips_tcp_not_shared_flop2 = True
        return trips_tcp_not_shared_flop1, trips_tcp_not_shared_flop2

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
        # Check if I have trips on a 'high' paired board
        if self.high_or_low_paired_board_flop1 == 'high':
            overcards_flop1_count = 0
            top_card_paired_trips_three_more_overcards_flop1 = True if self.flop1_nums[0] in self.num_list else False
            for card in self.num_list:
                if card > self.flop1_nums[2]:
                    overcards_flop1_count += 1
            top_card_paired_trips_three_more_overcards_flop1 = True if overcards_flop1_count >=3 and top_card_paired_trips_three_more_overcards_flop1 else False
            top_card_paired_trips_less_than_three_overcards_flop1 = True if overcards_flop1_count < 3 and top_card_paired_trips_three_more_overcards_flop1 else False
        if self.high_or_low_paired_board_flop2 == 'high':
            overcards_flop2_count = 0
            top_card_paired_trips_three_more_overcards_flop2 = True if self.flop2_nums[0] in self.num_list else False
            for card in self.num_list:
                if card > self.flop2_nums[2]:
                    overcards_flop2_count += 1
            top_card_paired_trips_three_more_overcards_flop2 = True if overcards_flop2_count >= 3 and top_card_paired_trips_three_more_overcards_flop2 else False
            top_card_paired_trips_less_than_three_overcards_flop2 = True if overcards_flop2_count < 3 and top_card_paired_trips_three_more_overcards_flop2 else False
        # Check if I have trips on a 'low' paired board
        if self.high_or_low_paired_board_flop1 == 'low':
            overcards_to_non_top_card_paired_flop1 = 0
            for card in self.num_list:
                if card > self.flop1_nums[0]:
                    overcards_to_non_top_card_paired_flop1 += 1
            non_top_card_paired_trips_in_my_hand_flop1 = True if self.flop1_nums[1] in self.num_list else False
            non_top_card_paired_trips_three_more_overcards_flop1 = True if overcards_to_non_top_card_paired_flop1 >= 3 and non_top_card_paired_trips_in_my_hand_flop1 else False
            non_top_card_paired_trips_less_than_three_overcards_flop1 = True if overcards_to_non_top_card_paired_flop1 < 3 and non_top_card_paired_trips_in_my_hand_flop1 else False
        if self.high_or_low_paired_board_flop2 == 'low':
            overcards_to_non_top_card_paired_flop2 = 0
            for card in self.num_list:
                if card > self.flop2_nums[0]:
                    overcards_to_non_top_card_paired_flop2 += 1
            non_top_card_paired_trips_in_my_hand_flop2 = True if self.flop2_nums[1] in self.num_list else False
            non_top_card_paired_trips_three_more_overcards_flop1 = True if overcards_to_non_top_card_paired_flop2 >= 3 and non_top_card_paired_trips_in_my_hand_flop2 else False
            non_top_card_paired_trips_less_than_three_overcards_flop1 = True if overcards_to_non_top_card_paired_flop2 < 3 and non_top_card_paired_trips_in_my_hand_flop2 else False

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

        # Nullify if board paired or flush completed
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

        return top_two_pair_flop1, top_two_pair_flop2, top_two_pair_cards_flop1, top_two_pair_cards_flop2
    
    def flopped_two_pair_with_top_pair(self):
        flopped_two_pair_with_top_pair_flop1 = True if self.flopped_any_two_pair_flop1 and self.flop1_nums[0] in self.num_list else False
        flopped_two_pair_with_top_pair_flop2 = True if self.flopped_any_two_pair_flop2 and self.flop2_nums[0] in self.num_list else False
        return flopped_two_pair_with_top_pair_flop1, flopped_two_pair_with_top_pair_flop2

    def overpair_on_flop(self):
        """
        Returns True if I have an overpair to the flop.
        """
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        overpair_to_flop1 = False
        overpair_to_flop2 = False
        count_of_each_nums_in_num_list = Counter(self.num_list)  # Counter(10: 2, 7: 1, 4: 1})
        pairs_in_my_hand = [card for card in count_of_each_nums_in_num_list if count_of_each_nums_in_num_list[card] >= 2]

        for num in pairs_in_my_hand:
            if num > flop1_nums[0]:
                overpair_to_flop1 = True
            if num > flop2_nums[0]:
                overpair_to_flop2 = True

        return overpair_to_flop1, overpair_to_flop2

    def nut_flush_check(self):
        """
        This function will check if I have the nut flush.
        A bit awkward to check if I have nut flush; the way I do it is to check if in my hand I have the particular
        number of the nut flush card, and keep track of all the INDEXES of the nums in my hand that matches this number.
        Then need to look in my hand and check if for those INDEXES, the suit is the same as the nut flush suit.
        """
        flop1_nut_flush = False
        flop2_nut_flush = False
        flop1_nut_flush_nums_index_tracker = []
        flop2_nut_flush_nums_index_tracker = []
        if self.is_flush_completed_on_flop1:
            for pos,card in enumerate(self.num_list):
                if card == self.nut_flush_nums_flop1:
                    flop1_nut_flush_nums_index_tracker.append(pos)
        for index in flop1_nut_flush_nums_index_tracker:
            if self.suit_list[index] == self.nut_flush_suit_flop1:
                flop1_nut_flush = True
        if self.is_flush_completed_on_flop2:
            for pos,card in enumerate(self.num_list):
                if card == self.nut_flush_nums_flop2:
                    flop2_nut_flush_nums_index_tracker.append(pos)
        for index in flop2_nut_flush_nums_index_tracker:
            if self.suit_list[index] == self.nut_flush_suit_flop2:
                flop2_nut_flush = True

        return flop1_nut_flush, flop2_nut_flush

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

        e.g. Q98 and I have 13,11,10
        I remember stacking people when hitting the higher straight because people with 11,10 won't let it go
        even if higher straight comes in, i.e. if 11 or 10 hits on the turn or river!
        So this has value.
        N.B. An Excellent/Easy way to check this is to check if I have the 'nut wrap' and that the straight is completed!

        or if flop is 3 5 7 and I have 4 6 7 8 in my hand.

        I initially thought it had to be only closed straights, but I'm wrong:
        e.g. 3 5 6 and I have 4 7 8 9 in my hand!
        or 3 4 5 and I have 6 7 8 in my hand.

        N.B. See reasons_for_ratings 2
        """
        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1 = False
        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2 = False
        if self.is_flop1_rainbow:
            if self.three_card_wrap_combis_on_flop1 and self.two_card_combis_that_complete_the_straight_on_flop1:
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                    if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1 = True

        if self.is_flop2_rainbow:
            if self.three_card_wrap_combis_on_flop2 and self.two_card_combis_that_complete_the_straight_on_flop2:
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]):
                    if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                        flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2 = True

        # no need to nullify, if rainbow board and straight completed not possible for flush or board pair.
        return flopped_nut_straight_higher_straight_redraw_on_rainbow_flop1, flopped_nut_straight_higher_straight_redraw_on_rainbow_flop2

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
        This function will consider the scenario where I have an AKQJ10 wrap on:
        1) rainbow board - rate it a 6
        2) a non-rainbow board where I have at least Q high flush - rate it a 6 (not 6.5 as it is still a draw!)
        3) a non-rainbow board where I DO NOT have the flush draw or flush draw lower than Q - rate it a 5.5

        Reminder that in another function if I have nut flush draw with ANY wrap, it is rated a 6.75.
        """
        AKQJ10_wrap_on_flop1_in_my_hand = False
        AKQJ10_wrap_on_flop2_in_my_hand = False
        flop1_nums = set(num for num in self.flop1_nums)
        flop2_nums = set(num for num in self.flop2_nums)
        top_five_cards = {14, 13, 12, 11, 10}
        cards_in_both_flop1_and_top_5_cards = flop1_nums.intersection(top_five_cards)
        cards_in_both_flop2_and_top_5_cards = flop2_nums.intersection(top_five_cards)
        cards_in_top_5_cards_but_not_in_flop1 = [card for card in top_five_cards if card not in flop1_nums]
        cards_in_top_5_cards_but_not_in_flop2 = [card for card in top_five_cards if card not in flop2_nums]

        # check if there is AKQJ10 wrap and if I have the wrap
        if len(cards_in_both_flop1_and_top_5_cards) == 2 and len(cards_in_top_5_cards_but_not_in_flop1) == 3:
            three_wrap_cards_in_my_hand_flop1 = [card for card in cards_in_top_5_cards_but_not_in_flop1 if card in self.num_list]
            # For a wrap, there should be 2 cards on the flop in the top_5_cards and 3 cards NOT on the flop, and in my hand instead!
            if len(three_wrap_cards_in_my_hand_flop1) == 3:
                AKQJ10_wrap_on_flop1_in_my_hand = True
        if len(cards_in_both_flop2_and_top_5_cards) == 2 and len(cards_in_top_5_cards_but_not_in_flop2) == 3:
            three_wrap_cards_in_my_hand_flop2 = [card for card in cards_in_top_5_cards_but_not_in_flop2 if card in self.num_list]
            # For a wrap, there should be 2 cards on the flop in the top_5_cards and 3 cards NOT on the flop, and in my hand instead!
            if len(three_wrap_cards_in_my_hand_flop2) == 3:
                AKQJ10_wrap_on_flop2_in_my_hand = True

        # check if rainbow board
        AKQJ10_wrap_on_rainbow_flop1_board = True if AKQJ10_wrap_on_flop1_in_my_hand and not self.is_flush_draw_on_flop1 else False
        AKQJ10_wrap_on_rainbow_flop2_board = True if AKQJ10_wrap_on_flop2_in_my_hand and not self.is_flush_draw_on_flop2 else False

        # check if non-rainbow board and if so if I have the flush draw (Q' high at least)
        AKQJ10_wrap_with_flush_redraw_flop1 = False
        AKQJ10_wrap_with_flush_redraw_flop2 = False

        if AKQJ10_wrap_on_flop1_in_my_hand and self.is_flush_draw_on_flop1:
            index_of_flush_suit = [self.suit_list.index(card_suit) for card_suit in self.suit_list if card_suit == self.nut_flush_draw_suit_on_flop1]
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:
                if index_of_flush_suit:
                    if self.num_list[index_of_flush_suit[0]] >= 12:
                        AKQJ10_wrap_with_flush_redraw_flop1 = True

        if AKQJ10_wrap_on_flop2_in_my_hand and self.is_flush_draw_on_flop2:
            index_of_flush_suit = [self.suit_list.index(card_suit) for card_suit in self.suit_list if card_suit == self.nut_flush_draw_suit_on_flop2]
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2:
                if index_of_flush_suit:
                    if self.num_list[index_of_flush_suit[0]] >= 12:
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

    def wrap_top_two_pair_or_two_pair_with_top_pair(self):
        """
        N.B.!!!!!
        Even though name says top two pair, I'll pass it if I have two pair and one of the pairs is the top card, i.e. ACE
        """
        AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = False
        AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = False
        if self.AKQJ10_wrap_on_rainbow_flop1_board and (self.flopped_top_two_pair_on_flop1 or self.flopped_two_pair_with_top_pair_flop1):
            AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = True
        if self.AKQJ10_wrap_on_rainbow_flop2_board and (self.flopped_top_two_pair_on_flop2 or self.flopped_two_pair_with_top_pair_flop2):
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
        flopped_top_two_pair_above_ten_flop1 = True if self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list else False
        flopped_top_two_pair_above_ten_flop2 = True if self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list else False
        # Nullification
        if not self.nothing_completed_flop1:
            flopped_top_two_pair_above_ten_flop1 = False
        if not self.nothing_completed_flop2:
            flopped_top_two_pair_above_ten_flop2 = False
        return flopped_top_two_pair_above_ten_flop1, flopped_top_two_pair_above_ten_flop2

    def top_two_pair_on_dry_flop(self):
        top_two_pair_dry_flop1 = True if self.flopped_top_two_pair_on_flop1 and self.dry_flop1 else False
        top_two_pair_dry_flop2 = True if self.flopped_top_two_pair_on_flop2 and self.dry_flop2 else False
        return top_two_pair_dry_flop1, top_two_pair_dry_flop2

    def top_two_pair_with_ace_or_king_one_toned_flop(self):
        top_two_pair_with_ace_or_king_one_toned_flop1 = True if self.flopped_top_two_pair_on_flop1 and (self.flop1_nums[0] == 14 or self.flop1_nums[0] == 13) and self.flop1_one_toned else False
        top_two_pair_with_ace_or_king_one_toned_flop2 = False if self.flopped_top_two_pair_on_flop2 and (self.flop2_nums[0] == 14 or self.flop2_nums[0] == 13) and self.flop2_one_toned else False
        return top_two_pair_with_ace_or_king_one_toned_flop1, top_two_pair_with_ace_or_king_one_toned_flop2

    def any_set_on_dry_flop(self):
        any_set_on_dry_flop1 = True if self.flopped_what_set_flop1 and self.dry_flop1 else False
        any_set_on_dry_flop2 = True if self.flopped_what_set_flop2 and self.dry_flop2 else False
        return any_set_on_dry_flop1, any_set_on_dry_flop2

    def any_set_on_one_toned_flop(self):
        any_set_on_one_toned_flop1 = True if self.flopped_what_set_flop1 and self.flop1_one_toned else False
        any_set_on_one_toned_flop2 = True if self.flopped_what_set_flop2 and self.flop2_one_toned else False
        return any_set_on_one_toned_flop1, any_set_on_one_toned_flop2

    def AKQJ10_wrap_nut_flush_draw(self):
        AKQJ10_wrap_nut_flush_draw_flop1 = True if self.AKQJ10_wrap_with_flush_redraw_flop1 and self.flopped_nut_flush_draw_flop1 else False
        AKQJ10_wrap_nut_flush_draw_flop2 = True if self.AKQJ10_wrap_with_flush_redraw_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return AKQJ10_wrap_nut_flush_draw_flop1, AKQJ10_wrap_nut_flush_draw_flop2

    def nut_flush_draw_inside_straight_draw_flop(self):
        flopped_nut_flush_draw_inside_straight_draw_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flopped_nut_flush_draw_flop1 else False
        flopped_nut_flush_draw_inside_straight_draw_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return flopped_nut_flush_draw_inside_straight_draw_flop1, flopped_nut_flush_draw_inside_straight_draw_flop2

    def nut_flush_nut_wrap_draw(self):
        nut_flush_nut_wrap_draw_flop1 = True if self.flopped_nut_wrap_on_any_flop1 and self.nut_flush_draw_flop1 else False
        nut_flush_nut_wrap_draw_flop2 = True if self.flopped_nut_wrap_on_any_flop2 and self.nut_flush_draw_flop2 else False

        return nut_flush_nut_wrap_draw_flop1, nut_flush_nut_wrap_draw_flop2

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

    def nut_flush_draw(self):
        """returns True if we have the nut flush draw in our hand.
        Careful with the positioning, you need to check that you have like the Ace of clubs, can't check
        ace and clubs seprately in the code! - or you can make a mistake where you have ace and clubs
        but clubs is for another card."""

        nut_flush_draw_flop1 = False
        nut_flush_draw_flop2 = False
        nut_flush_draw_nums_index_on_flop1 = []
        nut_flush_draw_nums_index_on_flop2 = []
        if self.nut_flush_draw_nums_on_flop1 in self.num_list:
            for pos, num in enumerate(self.num_list):
                if num == self.nut_flush_draw_nums_on_flop1:
                    nut_flush_draw_nums_index_on_flop1.append(pos)
            for nut_flush_num_index in nut_flush_draw_nums_index_on_flop1:
                if self.suit_list[nut_flush_num_index] == self.nut_flush_draw_suit_on_flop1:
                    # check that I have the flush draw as well
                    if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:
                        nut_flush_draw_flop1 = True
        # Check that I have the flush draw! i.e. two of the suits
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:
            nut_flush_draw_flop1 = False

        if self.nut_flush_draw_nums_on_flop2 in self.num_list:
            for pos, num in enumerate(self.num_list):
                if num == self.nut_flush_draw_nums_on_flop2:
                    nut_flush_draw_nums_index_on_flop2.append(pos)
            for nut_flush_num_index in nut_flush_draw_nums_index_on_flop2:
                if self.suit_list[nut_flush_num_index] == self.nut_flush_draw_suit_on_flop2:
                    if self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2:
                        nut_flush_draw_flop2 = True
        # Check that I have the flush draw! i.e. two of the suits
        if not self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2:
            nut_flush_draw_flop2 = False

        # Nullify flush draw if board paired or flush completed
        flop_suit = [card[1] for card in self.flop1]
        if len(set(flop_suit)) == 1:
            # Flush completed already, no flush draw
            nut_flush_draw_flop1 = False
        flop_nums = [card[0] for card in self.flop1]
        if len(set(flop_nums)) < 3:
            nut_flush_draw_flop1 = False
        flop_suit = [card[1] for card in self.flop2]
        if len(set(flop_suit)) == 1:
            # Flush completed already, no flush draw
            nut_flush_draw_flop2 = False
        flop_nums = [card[0] for card in self.flop2]
        if len(set(flop_nums)) < 3:
            nut_flush_draw_flop2 = False

        # Nullify if board paired
        nut_flush_draw_flop1 = False if self.is_board_paired_on_flop1 else nut_flush_draw_flop1
        nut_flush_draw_flop2 = False if self.is_board_paired_on_flop2 else nut_flush_draw_flop2

        return nut_flush_draw_flop1, nut_flush_draw_flop2

    def any_straight_or_wrap_draw_in_my_hand(self):
        """Returns True if I have ANY straight or wrap draw on the flop"""
        flopped_any_wrap_draw_flop1 = False
        flopped_any_wrap_draw_flop2 = False
        flopped_any_straight_draw_flop1 = False
        flopped_any_straight_draw_flop2 = False
        # check if there is a wrap possible on flop and if I have any wrap
        if self.three_card_wrap_combis_on_flop1 and any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1):
            flopped_any_wrap_draw_flop1 = True
        if self.three_card_wrap_combis_on_flop2 and any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2):
            flopped_any_wrap_draw_flop2 = True
        # check if there is a straight draw possible and if I have it
        if self.two_card_straight_draw_combi_flop1 and any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop1):
            flopped_any_straight_draw_flop1 = True
        if self.two_card_straight_draw_combi_flop2 and any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop2):
            flopped_any_straight_draw_flop2 = True
        # nullify if any of these completed: flush, board pair or straight
        if self.is_straight_completed_on_flop1 or self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flopped_any_wrap_draw_flop1 = False
            flopped_any_straight_draw_flop1 = False
        if self.is_straight_completed_on_flop2 or self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flopped_any_wrap_draw_flop2 = False
            flopped_any_straight_draw_flop2 = False
        return flopped_any_straight_draw_flop1, flopped_any_straight_draw_flop2, flopped_any_wrap_draw_flop1, flopped_any_wrap_draw_flop2
    
    def flopped_any_straight_draw_on_straight_completed_flop(self):
        """
        Initially I was writing out combis, but actually no need- if I have any combis from 
        two_card_straight_draw_combi; then I have a straight draw! 
        Even if the straight is already completed.
        """
        flopped_straight_draw_on_straight_completed_board_flop1 = True if self.flopped_any_straight_draw_flop1 and self.is_straight_completed_on_flop1 else False
        flopped_straight_draw_on_straight_completed_board_flop2 = True if self.flopped_any_straight_draw_flop2 and self.is_straight_completed_on_flop2 else False
        return flopped_straight_draw_on_straight_completed_board_flop1, flopped_straight_draw_on_straight_completed_board_flop2

    def flopped_inside_straight_draw_and_overpair_one_toned_flop(self):
        flopped_inside_straight_draw_and_overpair_one_toned_flop1 = True if self.flopped_inside_straight_draw_on_flop1 and self.flop1_one_toned and self.overpair_on_flop1 else False
        flopped_inside_straight_draw_and_overpair_one_toned_flop2 = True if self.flopped_inside_straight_draw_on_flop2 and self.flop2_one_toned and self.overpair_on_flop2 else False
        return flopped_inside_straight_draw_and_overpair_one_toned_flop1, flopped_inside_straight_draw_and_overpair_one_toned_flop2

    def flopped_flush_and_wrap_above_ten(self):
        flopped_flush_and_wrap_above_ten_flop1 = False
        flopped_flush_and_wrap_above_ten_flop2 = False
        # find how high my flush draw is
        flush_draw_num_flop1 = 0
        flush_draw_num_flop2 = 0
        if self.flopped_any_flush_draw_flop1:
            flush_suit_index = self.suit_list.index(self.nut_flush_draw_suit_on_flop1)
            flush_draw_num_flop1 = self.num_list[flush_suit_index]
        if self.flopped_any_flush_draw_flop2:
            flush_suit_index = self.suit_list.index(self.nut_flush_draw_suit_on_flop2)
            flush_draw_num_flop2 = self.num_list[flush_suit_index]

        # wrap draw with num above 10, and wrap in my hand
        if self.is_wrap_draw_on_flop1 and all(card in self.num_list for card in (wrap_combi for wrap_combi in self.three_card_wrap_combis_on_flop1 if any(num > 10 for num in wrap_combi))):
            if flush_draw_num_flop1 > 10:
                flopped_flush_and_wrap_above_ten_flop1 = True
        if self.is_wrap_draw_on_flop2 and all(card in self.num_list for card in (wrap_combi for wrap_combi in self.three_card_wrap_combis_on_flop2 if any(num > 10 for num in wrap_combi))):
            if flush_draw_num_flop2 > 10:
                flopped_flush_and_wrap_above_ten_flop2 = True

        return flopped_flush_and_wrap_above_ten_flop1, flopped_flush_and_wrap_above_ten_flop2

    # def flopped_nut_straight_draws(self):
    #     """There are times I want to rate my hands if I have nutted straight draws
    #     That is on
    #     e.g. 10 9 board ; 12,11 and 11, 8 would be nutted, (8 7 would not be)
    #     e.g. 10 8 board ; 11 9 and 9 7 would be nutted
    #     e.g. 10 7 board ; 9 8  would be nutted
    #
    #     Above are all scenarios, then again when I look at first example, a 6 would make the nut straight.
    #     And 11 would make a non-nut but disguised straight.
    #
    #     So I don't think it's worth making the distinction with nutted and non-nutted straight draws.
    #     """

    def inside_straight_draw_on_flop(self):
        """
        Will return True if I have any nutted inside straight draws; e.g.
        10 9 on 7 6 2;  8 makes the straight
        8 5  on 14 6 4;  7 makes the straight
        5 2 on direct above; go on, not nutted but I'll take it.
        What I wanted to avoid is the nut low, e.g. if 10 9 on board and I have 7 6;
        I'll avoid this but add all others, because the most obv straight got there, i.e. 12 11
        """
        if 14 in self.num_list:
            self.num_list.append(1)

        flop1_inside_straight_draw = False
        flop2_inside_straight_draw = False

        flop1_and_flop2 = [self.flop1_nums, self.flop2_nums]

        for flop_nums in flop1_and_flop2:
            if flop_nums[0] - flop_nums[1] == 1:  # 10 9
                if flop_nums[0] + 1 in self.num_list and flop_nums[0] + 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 1:
                if flop_nums[1] + 1 in self.num_list and flop_nums[1] + 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[0] - flop_nums[1] == 2:  # 10 8 ; I have 12 9 or 9 6 or 9 7
                if flop_nums[0] + 2 in self.num_list and flop_nums[1] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 1 in self.num_list and flop_nums[1] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 2:
                if flop_nums[1] + 2 in self.num_list and flop_nums[2] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[0] - flop_nums[1] == 3:
                if flop_nums[0] + 2 in self.num_list and flop_nums[0]-1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] + 1 in self.num_list and flop_nums[1] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 1 in self.num_list and flop_nums[1] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[0] - 1 in self.num_list and flop_nums[1] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
            if flop_nums[1] - flop_nums[2] == 3:
                if flop_nums[1] + 2 in self.num_list and flop_nums[1]-1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] + 1 in self.num_list and flop_nums[2] + 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 2 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw
                if flop_nums[1] - 1 in self.num_list and flop_nums[2] - 1 in self.num_list:
                    flop1_inside_straight_draw = True if flop_nums == self.flop1_nums else flop1_inside_straight_draw
                    flop2_inside_straight_draw = True if flop_nums == self.flop2_nums else flop2_inside_straight_draw

        # Nullification board paired or flush complete
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flop1_inside_straight_draw = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flop2_inside_straight_draw = False

        if 1 in self.num_list:
            self.num_list.remove(1)

        return flop1_inside_straight_draw, flop2_inside_straight_draw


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
            flush_draw_flop1 = False
        return flush_draw_flop1, flush_draw_flop2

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
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1 or self.is_straight_completed_on_flop1:
            flopped_two_pairs_on_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2 or self.is_straight_completed_on_flop2:
            flopped_two_pairs_on_flop2 = False
        return flopped_two_pairs_on_flop1, flopped_two_pairs_on_flop2


# x = AnalyseMyHandOnFlop()
# AnalyseMyHandOnFlop.organise_flop('whatever')

# x = FlopHelper()
