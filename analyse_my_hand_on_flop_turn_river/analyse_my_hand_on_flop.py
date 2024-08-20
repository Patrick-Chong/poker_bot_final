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
        self.wrap_draw_on_flop_generator = FlopHelper.wrap_draw_on_flop(self.flop1)
        self.is_wrap_draw_on_flop1 = self.wrap_draw_on_flop_generator[0]
        self.is_wrap_closed_on_flop1 = self.wrap_draw_on_flop_generator[1]
        self.three_card_wrap_combis_on_flop1 = self.wrap_draw_on_flop_generator[2]
        self.wrap_draw_on_flop_generator = FlopHelper.wrap_draw_on_flop(self.flop2)
        self.is_wrap_draw_on_flop2 = self.wrap_draw_on_flop_generator[0]
        self.is_wrap_closed_on_flop2 = self.wrap_draw_on_flop_generator[1]
        self.three_card_wrap_combis_on_flop2 = self.wrap_draw_on_flop_generator[2]

        # Is there a straight draw on either flops
        self.straight_draw_on_flop_generator = self.straight_draw_on_flop()
        self.two_card_straight_draw_combi_flop1 = self.straight_draw_on_flop_generator[0]
        self.two_card_straight_draw_combi_flop2 = self.straight_draw_on_flop_generator[1]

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

        self.one_toned_flop_generator = self.one_toned_flop()
        self.one_toned_flop1 = self.one_toned_flop_generator[0]
        self.one_toned_flop2 = self.one_toned_flop_generator[1]

        self.nothing_completed_generator = self.nothing_completed()
        self.nothing_completed_flop1 = self.nothing_completed_generator[0]
        self.nothing_completed_flop2 = self.nothing_completed_generator[1]
        
        # This is to help the wrap condition for both_flop_combination_rating_check #3
        self.wrap_condition_for_very_connected_board = self.wrap_condition_for_very_connected_board_gen()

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
        paired_card_flop1 = None
        paired_card_flop2 = None
        if is_flop1_paired:
            high_or_low_paired_board_flop1 = 'high' if flop1_nums[0] == flop1_nums[1] else 'low'
            paired_card_flop1 = flop1_nums[0] if high_or_low_paired_board_flop1 == 'high' else flop1_nums[2]
        else:
            high_or_low_paired_board_flop1 = None
        if is_flop2_paired:
            high_or_low_paired_board_flop2 = 'high' if flop2_nums[0] == flop2_nums[1] else 'low'
            paired_card_flop2 = flop2_nums[0] if high_or_low_paired_board_flop2 == 'high' else flop2_nums[2]
        else:
            high_or_low_paired_board_flop2 = None

        return is_flop1_paired, high_or_low_paired_board_flop1, paired_card_flop1, is_flop2_paired, high_or_low_paired_board_flop2, paired_card_flop2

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

        For the consideration of 14 for 1, I'll just check that if two cards on the flop are between 2 to 5, and
        third card is 14, then two other cards must be straight completing.
        OR
        If three cards on the flop are between 2-5, then made straight possible with 14 (i.e. 1)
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

        Note that if there is a two gapper between first two cards, there must be a gap greater than one between
        the second and third card, otherwise it is a made straight...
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
        if flop_nums[0] - flop_nums[1] == 3 and flop_nums[1] - flop_nums[2] > 1:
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
        if flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] > 3:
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

    def straight_draw_on_flop(self):
        """
        This function will simply return a list of all the two card straight draw combis.

        The way to check is to make sure there is at most two gaps between each card and also enough gap between
        the last card so that a made straight is not possible.

        (R)!! ONE THING TO NOTE IS THAT I DO NEED TO CONSIDER THE EDGE CASES.
        e.g. if flop if 14, 13, 2.
        Then DO NOT return [16, 15] as one of the options, because often in other functions I
        reference two_card_straight_combis_on_flop1[0].
        """
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]
        both_flop_nums = [flop1_nums, flop2_nums]
        two_card_straight_combis_on_flop1 = []
        two_card_straight_combis_on_flop2 = []

        for pos, flop_nums in enumerate(both_flop_nums):
            two_card_straight_combis_on_flop = []
            # if no gap between first two cards and gap of 4 between second and third card
            # e.g. 10 9 5 ; if 10 9 6 then made straight is on board
            if flop_nums[0] - flop_nums[1] == 1 and flop_nums[1] - flop_nums[2] >= 4:
                if flop_nums[0] <= 12:
                    two_card_straight_combis_on_flop.append([flop_nums[0] + 2, flop_nums[0] + 1])  # 12 11
                    two_card_straight_combis_on_flop.append([flop_nums[0] + 1, flop_nums[1] - 1])  # 11 8
                    two_card_straight_combis_on_flop.append([flop_nums[1] - 1, flop_nums[1] - 2])  # 8 7
                else:
                    # edge case if first card is 14 or 13, because can't go higher than that
                    # 13 12 x
                    if flop_nums[0] == 13:
                        # two_card_straight_combis_on_flop.append([flop_nums[0] + 1, flop_nums[1] - 1])  # 14 11 - this is too weak, don't add it only 4 clean outs; look at unit test for more details
                        two_card_straight_combis_on_flop.append([flop_nums[1] - 1, flop_nums[1] - 2])  # 11 10
                    # 14 13 x
                    elif flop_nums[0] == 14:
                        two_card_straight_combis_on_flop.append([flop_nums[1] - 1, flop_nums[1] - 2])  # 12 11

            # One gap between top two cards and gap of at least 3 between second and third card
            # e.g. 10 8 5
            if flop_nums[0] - flop_nums[1] == 2 and flop_nums[1] - flop_nums[2] >= 3:
                if flop_nums[0] <= 13:
                    two_card_straight_combis_on_flop.append([flop_nums[0] + 1, flop_nums[0] - 1])  # 11 9
                    two_card_straight_combis_on_flop.append([flop_nums[0] - 1, flop_nums[1] - 1])  # 9 7

                else:
                    # edge case if first card is 14, because can't go higher than that
                    # 14 12 x
                    # Passing, I don't want to consider a gut-shot, not strong enough
                    pass

            # Two gap between top two cards and gap of at least 2 between second and third card
            # e.g. 10 7 5
            if flop_nums[0] - flop_nums[1] == 3 and flop_nums[1] - flop_nums[2] >= 2:
                if flop_nums[0] == 14:
                    # We would have a gutshot here of 14 12, I am not adding as this is too weak.
                    pass
                else:
                    two_card_straight_combis_on_flop.append([flop_nums[0] - 1, flop_nums[0] - 2])  # 9 8

            # if no gap between second and third card and a gap of 4 between first two cards
            # e.g. 10 6 5 ; if 9 6 5 then made straight is on board
            if flop_nums[1] - flop_nums[2] == 1 and flop_nums[0] - flop_nums[1] >= 4:
                two_card_straight_combis_on_flop.append([flop_nums[1] + 2, flop_nums[1] + 1])  # 8 7
                two_card_straight_combis_on_flop.append([flop_nums[1] + 1, flop_nums[2] - 1])  # 7 4
                two_card_straight_combis_on_flop.append([flop_nums[2] - 1, flop_nums[2] - 2])  # 4 3
            if pos == 0:
                two_card_straight_combis_on_flop1 = two_card_straight_combis_on_flop
            else:
                two_card_straight_combis_on_flop2 = two_card_straight_combis_on_flop

        # Nullify straight if any of these completed: straight, flush, board paired
        if self.is_straight_completed_on_flop1 or self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            two_card_straight_combis_on_flop1 = []
        if self.is_straight_completed_on_flop2 or self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            two_card_straight_combis_on_flop2 = []

        return two_card_straight_combis_on_flop1, two_card_straight_combis_on_flop2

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
        flop1_nums = [card[0] for card in self.flop1]
        flop2_nums = [card[0] for card in self.flop2]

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
        """Returns True if the board is one toned, i.e. only flush draw or straight draw present but NOT both."""
        flop1_one_toned = False
        flop2_one_toned = False
        if (self.is_flush_draw_on_flop1 and not self.two_card_straight_draw_combi_flop1) or (not self.is_flush_draw_on_flop1 and self.two_card_straight_draw_combi_flop1):
            flop1_one_toned = True
        if (self.is_flush_draw_on_flop2 and not self.two_card_straight_draw_combi_flop2) or (not self.is_flush_draw_on_flop2 and self.two_card_straight_draw_combi_flop2):
            flop2_one_toned = True
        return flop1_one_toned, flop2_one_toned

    def nothing_completed(self):
        """Returns True if nothing had completed on a particular flop, including: flush, straight or board pair. """
        flop1_nothing_completed = True if (not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1 and not self.is_board_paired_on_flop1) else False
        flop2_nothing_completed = True if (not self.is_flush_completed_on_flop2 and not self.is_straight_completed_on_flop2 and not self.is_board_paired_on_flop2) else False
        return flop1_nothing_completed, flop2_nothing_completed
    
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


class AnalyseFlopDecision:

    def __init__(self, guy_to_right_bet_size, pot_size,
                 my_position, num_list, suit_list, big_blind):

        self.guy_to_right_bet_size = guy_to_right_bet_size
        self.pot_size = pot_size
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list
        self.big_blind = big_blind

        # self.check_raise_f = self.helper_check_raise()  # UNUSED CURRENTLY, USE LATER
        self.check_bet_three_bet_behind_me = self.check_bet_three_bet()

    def has_it_been_three_bet_or_more(self):
        """This won't be perfect because someone could bet small, and someone after that could raise pot.
        So it won't be exactly 3 or 4x pot for example.
        To be safe, I would say that since a 'BET' is 1X the pot. Let's say that 2.5X or more is considered a
        three bet.

        And I've checked that the pot size is how much is in the pot, and does NOT include what people
        have bet in this round of betting."""
        if self.guy_to_right_bet_size >= 2.5*self.pot_size:
            return True
        return False

    def first_bettor_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2, my_hand_rating_draw_on_flop1,
                             my_hand_rating_draw_on_flop2, AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me):
        """
        # 1.
        This function will cover the case where it is checked to me on the flop and I have something decent on one
        board and not much/nothing on the other board.
        Basically not enough for hand_rating to say 'BET'.

        # 2.
        If I have a closed straight on one board;
        - and any rating on other board
        - OR I am last to act and checked to me
        """
        if no_players_to_act_ahead_of_me > 2:
            return False

        # 1.
        if my_hand_rating_made_on_flop1 >= 6 or my_hand_rating_made_on_flop2 >= 6 or my_hand_rating_draw_on_flop1 >= 6 or my_hand_rating_draw_on_flop2 >= 6:
            return True
        #2.
        if AMHOF.nut_straight_on_closed_non_rainbow_board_flop1:
            if my_hand_rating_made_on_flop2:
                return True
            if not guy_to_right_bet_size and no_players_to_act_ahead_of_me==0:
                return True
        if AMHOF.nut_straight_on_closed_non_rainbow_board_flop2:
            if my_hand_rating_made_on_flop1:
                return True
            if not guy_to_right_bet_size and no_players_to_act_ahead_of_me==0:
                return True
        return False

    def analyse_action_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2, my_hand_rating_draw_on_flop1,
                               my_hand_rating_draw_on_flop2, AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me):
        """
        For one-bet:
        6.75 MADE;
        MADE 6.75 + MADE 6.75 -> BET, get it in
        MADE 6.75 + DRAW 6.75 -> BET, get it in
        MADE 6.75 + any other MADE hand -> BET if no one bet else CALL / check if three bet (see below)
        MADE 6.75 + DRAW 6 or DRAW 5.5 -> BET if no one bet else CALL / check if three bet (see below)
        DRAW 6.75 + DRAW 6 -> BET if no one bet else CALL
        For any 6 + x combo that I have BET if no one else bet else CALL / check if three bet (see below)
        Looking at 5 it is a bit weak to bet, and not ideal to face a check raise, so CHECK, CALL. And fold to a three bet.


        N.B.!!!
        As a reminder, look at ''both_flop_combination_rating_check'' - this also rated my hands in special cases,
        where one hand is super strong and other is not as strong.
        """

        # N.B. Strategy wise, only do first bettor when you are last to act or second last.
        # Unlike exploit, there can be more players in the pot because you are not firing with nothing,
        # you actually have equity.
        # OR for now let's say if there are two people ahead of me I will still run first_bettor
        first_bettor = self.first_bettor_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                 my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                 AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me)


        # TO DO: If my SPR is <= 1.2 on the flop, then pot and go all in regardless, too shallow to do anything else

        # If it has been three-bet I'll assume opp is willing to go all-in, so make sure that the strength of
        # my hand is high enough to continue - in particular that I CANNOT be 'dead' on one board.
        # If my rating on both boards is e.g. 6 or above, then I know I can't be dead on either.
        if self.has_it_been_three_bet_or_more():
            if not all([(my_hand_rating_made_on_flop1 >= 6 or my_hand_rating_made_on_flop2 >= 6) and (
                    my_hand_rating_draw_on_flop1 >= 6 or my_hand_rating_draw_on_flop2 >= 6)]):
                return 'FOLD', first_bettor, False

        # N.B. Third item we return is check_raise
        # both made > 6.75 and > 6
        if my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_made_on_flop2 >= 6:
            return 'BET', first_bettor, True
        if my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_made_on_flop1 >= 6:
            return 'BET', first_bettor, True
        # both draw 6.75
        if my_hand_rating_draw_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 == 6.75:
            return 'BET', first_bettor, True
        # made 6.75 + draw >= 6
        if my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 >= 6:
            return 'BET', first_bettor, True
        if my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_draw_on_flop1 >= 6:
            return 'BET', first_bettor, True

        # bet if no one bet, else call
        # made 6.75 + any made hand on other board
        if (my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_made_on_flop2) or (my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_made_on_flop1):
            if not self.guy_to_right_bet_size:
                return 'BET', first_bettor, True
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', first_bettor, False

        # made 6.75 + draw 6 or 5.5
        if (my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 in (6, 5.5)) or (my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_draw_on_flop1 in (6, 5.5)):
            if not self.guy_to_right_bet_size:
                return 'BET', first_bettor, True
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', first_bettor, False

        # any 6 + x combo
        if (my_hand_rating_made_on_flop1 >= 6 or my_hand_rating_draw_on_flop1 >= 6) and any([my_hand_rating_made_on_flop2, my_hand_rating_draw_on_flop2]):
            if not self.guy_to_right_bet_size:
                return 'BET', first_bettor, False
            else:
                # three-bet is handled above so if here I am facing just a BET
                return 'CALL', first_bettor, False

        if (my_hand_rating_made_on_flop2 == 6 or my_hand_rating_draw_on_flop2 == 6) and any([my_hand_rating_made_on_flop1, my_hand_rating_draw_on_flop1]):
            if not self.guy_to_right_bet_size:
                return 'BET', first_bettor, False
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', first_bettor, False

        # check fold, my hand not strong enough to continue
        if not self.guy_to_right_bet_size:
            print('everyone checked behind me, so I am checking')
            logger.info('everyone checked behind me, so I am checking')
            return 'CALL', first_bettor, False
        else:
            print('someone bet, my hand is not strong enough to continue')
            logger.info('someone bet, my hand is not strong enough to continue')
            return 'FOLD', first_bettor, False

    def check_bet_three_bet(self):
        """
        This function simply returns if the action behind me is 'check', 'bet', 'three_bet'.
        'three_bet' represents all in.
        If someone has three_bet post flop, they are committed.
        """
        if self.guy_to_right_bet_size == 0:
            return 'check'
        if self.guy_to_right_bet_size <= self.pot_size:
            return 'bet'
        else:
            return 'three_bet'

    # def helper_check_raise(self):
    #     """
    #     This function will return True is the SPR is such that betting pot on every street will
    #     not get the money in by the river.
    #     It will return False, if betting the pot every street will result in all the money going in.
    #
    #     Reminder:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
    #     """
        # return False if highest_spr_in_play <= 15 else True


class AnalyseMyHandOnFlop(FlopHelper):

    def __init__(self, num_list, suit_list, flop1, flop2, my_position):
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

        # rated 5 DRAW - needs to be higher up as others use it
        self.nut_flush_draw_generator = self.nut_flush_draw()
        self.nut_flush_draw_flop1 = self.nut_flush_draw_generator[0]
        self.nut_flush_draw_flop2 = self.nut_flush_draw_generator[1]

        self.list_of_nums_pairs_in_my_hand = self.paired_nums_in_my_hand()
        self.over_pair_non_completed_flop_generator = self.over_pair_non_completed_flop()
        self.over_pair_non_completed_flop1 = self.over_pair_non_completed_flop_generator[0]
        self.over_pair_non_completed_flop2 = self.over_pair_non_completed_flop_generator[1]

        # Helpers; checks if I have: (nut flush draw, set, check_raise)
        self.flopped_nut_flush_draw_generator = self.helper_flopped_nut_flush_draw()
        self.flopped_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[0]
        self.flopped_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[1]
        self.flopped_second_nut_flush_draw_flop1 = self.flopped_nut_flush_draw_generator[2]
        self.flopped_second_nut_flush_draw_flop2 = self.flopped_nut_flush_draw_generator[3]

        self.flopped_set_generator = self.helper_set_checker()
        self.flopped_set_flop1 = self.flopped_set_generator[0]
        self.flopped_set_flop2 = self.flopped_set_generator[1]

        # Rated 4
        # 1) Any straight or wrap   2) Any flush draw    3) two pair  4) Any made straight
        # I am adding the 4 rated hands higher up because the lower functions reference some of these so they need to come before

        self.any_flush_draw_generator = self.any_flush_draw()
        self.any_flush_draw_flop1 = self.any_flush_draw_generator[0]
        self.any_flush_draw_flop2 = self.any_flush_draw_generator[1]

        self.any_made_flush_generator = self.any_made_flush()
        self.any_made_flush_flop1 = self.any_made_flush_generator[0]
        self.any_made_flush_flop2 = self.any_made_flush_generator[1]

        self.any_two_pair_generator = self.any_two_pair()
        self.any_two_pair_flop1 = self.any_two_pair_generator[0]
        self.any_two_pair_flop2 = self.any_two_pair_generator[1]

        self.any_non_nut_straight_generator = self.any_non_nut_straight()
        self.flopped_any_non_nut_straight_flop1 = self.any_non_nut_straight_generator[0]
        self.flopped_any_non_nut_straight_flop2 = self.any_non_nut_straight_generator[1]

        # HELPER FUNCTIONS
        # Two pair helper, don't move it further down because the block just below this references this
        self.top_two_pair_generator = self.top_two_pair()
        self.flopped_top_two_pair_on_flop1 = self.top_two_pair_generator[0]
        self.flopped_top_two_pair_on_flop2 = self.top_two_pair_generator[1]
        self.top_two_pair_cards_flop1 = self.top_two_pair_generator[2]
        self.top_two_pair_cards_flop2 = self.top_two_pair_generator[3]
        self.flopped_two_pair_with_top_pair_gen = self.flopped_two_pair_with_top_pair()
        self.flopped_two_pair_with_top_pair_flop1 = self.flopped_two_pair_with_top_pair_gen[0]
        self.flopped_two_pair_with_top_pair_flop2 = self.flopped_two_pair_with_top_pair_gen[1]
        
        # Overpair helper, check if I have an overpair to the board
        self.overpair_on_flop_generator = self.overpair_on_flop()
        self.overpair_on_flop1 = self.overpair_on_flop_generator[0]
        self.overpair_on_flop2 = self.overpair_on_flop_generator[1]

        # WHAT DO I HAVE - HAND RATINGS
        # Rated 7 (made)
        # 1) over-house  2) nut flush  3) quads  4) Nut flush draw both boards (neither boards paired)
        # 5) straight flush
        self.overhouse_check_on_flop_generator = self.over_house_check()
        self.overhouse_on_flop1 = self.overhouse_check_on_flop_generator[0]
        self.overhouse_on_flop2 = self.overhouse_check_on_flop_generator[1]

        self.nut_flush_check_on_flop_generator = self.nut_flush_check()
        self.flopped_nut_flush_on_flop1 = self.nut_flush_check_on_flop_generator[0]
        self.flopped_nut_flush_on_flop2 = self.nut_flush_check_on_flop_generator[1]
        # Nullify any_flush_draw if we have nut_flush_draw
        self.any_flush_draw_flop1 = self.any_flush_draw_flop1 if not self.flopped_nut_flush_on_flop1 else False
        self.any_flush_draw_flop2 = self.any_flush_draw_flop2 if not self.flopped_nut_flush_on_flop2 else False

        self.quads_check_generator = self.quads_checker()
        self.flopped_quads_flop1 = self.quads_check_generator[0]
        self.flopped_quads_flop2 = self.quads_check_generator[1]

        self.nut_flush_draw_both_flops_generator = self.nut_flush_draw_both_flops()
        self.same_nut_flush_draw_on_both_flop1_and_flop2 = self.nut_flush_draw_both_flops_generator

        self.flopped_straight_flush_on_either_flops = self.straight_flush()

        # Rated 6.75 (made)
        # 1) top set no made straight/flush     2) nut straight with flush/house redraw
        # 3) nut straight with higher straight redraw on rainbow board
        # 4) nut full house   5) nut flush draw + any set  6) AKQJ10 straight (on rainbow board)

        self.top_set_no_made_flush_straight_generator = self.top_set_no_made_flush_straight_checker()
        self.flopped_top_set_no_made_flush_straight_flop1 = self.top_set_no_made_flush_straight_generator[0]
        self.flopped_top_set_no_made_flush_straight_flop2 = self.top_set_no_made_flush_straight_generator[1]

        self.flopped_nut_straight_with_house_or_flush_redraw_generator = self.flopped_nut_straight_with_house_or_flush_redraw()
        self.flopped_nut_straight_with_house_or_flush_redraw_flop1 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[0]
        self.flopped_nut_straight_with_house_or_flush_redraw_flop2 = self.flopped_nut_straight_with_house_or_flush_redraw_generator[1]

        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop()
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[0]
        self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 = self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop_gen[1]

        self.nut_house_on_flop_generator = self.check_nut_house_on_flop()
        self.nut_house_on_flop1 = self.nut_house_on_flop_generator[0]
        self.nut_house_on_flop2 = self.nut_house_on_flop_generator[1]
        # If card is low paired, and you have house (with overhouse avail)
        # but the other high card is on other flop, then you have nut house! - i.e. the nuts!
        # I do consider this case in the self.check_nut_house_on_flop() function.

        self.nut_straight_with_AKQJ10_generator = self.nut_straight_with_AKQJ10()
        self.nut_straight_with_AKQJ10_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[0]
        self.nut_straight_with_AKQJ10_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[1]


        # Rated 5 DRAW - needs to be here, because middle_set_with_nut_wrap uses it.
        self.flopped_nut_wrap_on_rainbow_board_generator = self.flopped_nut_wrap_on_rainbow_board()
        self.flopped_nut_wrap_on_rainbow_board_flop1 = self.flopped_nut_wrap_on_rainbow_board_generator[0]
        self.flopped_nut_wrap_on_rainbow_board_flop2 = self.flopped_nut_wrap_on_rainbow_board_generator[1]
        # not rated, but helps with other hands to have it
        self.flopped_nut_wrap_on_non_rainbow_board_flop1 = self.flopped_nut_wrap_on_rainbow_board_generator[2]
        self.flopped_nut_wrap_on_non_rainbow_board_flop2 = self.flopped_nut_wrap_on_rainbow_board_generator[3]
        # non-nut wrap on rainbow board
        self.flopped_any_wrap_on_rainbow_board_flop1 = self.flopped_nut_wrap_on_rainbow_board_generator[4]
        self.flopped_any_wrap_on_rainbow_board_flop2 = self.flopped_nut_wrap_on_rainbow_board_generator[5]

        # Rated 6 (made)
        # 1) AKQJ10 straight (on non_rainbow board)  # 2) house with overhouse available
        # 3) Nut straight on closed rainbow board  # 4) Middle set with nut wrap redraw
        # 5) Underhouse (not sure how to rate this one)  # 6) trips - it is further down self.flopped_trips_flop1
        self.nut_straight_with_AKQJ10_non_rainbow_flop1 = self.nut_straight_with_AKQJ10_generator[2]
        self.nut_straight_with_AKQJ10_non_rainbow_flop2 = self.nut_straight_with_AKQJ10_generator[3]

        self.flopped_house_with_overhouse_avail_generator = self.flopped_house_with_overhouse_avail()
        self.flopped_house_with_overhouse_avail_flop1 = self.flopped_house_with_overhouse_avail_generator[0]
        self.flopped_house_with_overhouse_avail_flop2 = self.flopped_house_with_overhouse_avail_generator[1]

        self.nut_straight_on_closed_rainbow_board_generator = self.nut_straight_on_closed_rainbow_board()
        self.nut_straight_on_closed_rainbow_board_flop1 = self.nut_straight_on_closed_rainbow_board_generator[0]
        self.nut_straight_on_closed_rainbow_board_flop2 = self.nut_straight_on_closed_rainbow_board_generator[1]

        self.middle_set_with_nut_wrap_generator = self.middle_set_with_nut_wrap()
        self.middle_set_with_nut_wrap_rainbow_board_flop1 = self.middle_set_with_nut_wrap_generator[0]
        self.middle_set_with_nut_wrap_rainbow_board_flop2 = self.middle_set_with_nut_wrap_generator[1]
        self.middle_set_with_nut_wrap_non_rainbow_board_flop1 = self.middle_set_with_nut_wrap_generator[2]
        self.middle_set_with_nut_wrap_non_rainbow_board_flop2 = self.middle_set_with_nut_wrap_generator[3]

        self.flopped_underhouse_generator = self.flopped_under_house()
        self.flopped_underhouse_flop1 = self.flopped_underhouse_generator[0]
        self.flopped_underhouse_flop2 = self.flopped_underhouse_generator[1]
        # nullifying any set if underhouse on board
        self.flopped_any_set_flop1 = self.flopped_set_flop1 if not self.flopped_underhouse_flop1 else False
        self.flopped_any_set_flop2 = self.flopped_set_flop2 if not self.flopped_underhouse_flop2 else False

        self.flopped_any_set_nothing_completed_flop_generator = self.flopped_any_set_nothing_completed_flop()
        self.flopped_any_set_nothing_completed_flop1 = self.flopped_any_set_nothing_completed_flop_generator[0]
        self.flopped_any_set_nothing_completed_flop2 = self.flopped_any_set_nothing_completed_flop_generator[1]

        self.flopped_top_two_pair_with_nut_flush_draw_generator = self.flopped_top_two_pair_with_nut_flush_draw()
        self.flopped_top_two_pair_with_nut_flush_draw_flop1 = self.flopped_top_two_pair_with_nut_flush_draw_generator[0]
        self.flopped_top_two_pair_with_nut_flush_draw_flop2 = self.flopped_top_two_pair_with_nut_flush_draw_generator[1]

        # Rated 5.5 (made)
        # 1) Nut straight on closed non-rainbow board  # 2) any set on a non-completed board (i.e. bottom or middle)
        # 3) nut straight on ANY board   4) top two pair where both cards are J+ and it is a rainbow board
        # 5) top two pair with Ace and at least 8
        self.nut_straight_on_closed_non_rainbow_board_generator = self.nut_straight_on_closed_non_rainbow_board()
        self.nut_straight_on_closed_non_rainbow_board_flop1 = self.nut_straight_on_closed_non_rainbow_board_generator[0]
        self.nut_straight_on_closed_non_rainbow_board_flop2 = self.nut_straight_on_closed_non_rainbow_board_generator[1]

        self.nut_straight_on_any_board_flop_generator = self.nut_straight_on_any_board_flop()
        self.nut_straight_on_any_board_flop1 = self.nut_straight_on_any_board_flop_generator[0]
        self.nut_straight_on_any_board_flop2 = self.nut_straight_on_any_board_flop_generator[1]

        self.top_two_pair_on_flop_rainbow_board_generator = self.high_two_pair_on_flop_rainbow_board()
        self.flopped_top_two_pair_jacks_plus_on_rainbow_flop1 = self.top_two_pair_on_flop_rainbow_board_generator[0]
        self.flopped_top_two_pair_jacks_plus_on_rainbow_flop2 = self.top_two_pair_on_flop_rainbow_board_generator[1]

        self.top_two_pair_ace_or_king_with_at_least_8_generator = self.top_two_pair_ace_or_king_with_at_least_8()
        self.top_two_pair_ace_or_king_with_at_least_8_flop1 = self.top_two_pair_ace_or_king_with_at_least_8_generator[0]
        self.top_two_pair_ace_or_king_with_at_least_8_flop2 = self.top_two_pair_ace_or_king_with_at_least_8_generator[1]

        # Rated 6 (draw) - needs ot be above 6.75 because 6 uses some of 6.75 stuff
        #  2) AKQJ10_wrap on non-rainbow board with Q high flush redraw
        #  3) trips with 3 or more overcards in hand   4) Nut flush + non-nut wrap draw
        #  5) nut flush draw + open-ended straight draw
        self.AKQJ10_wrap_generator = self.AKQJ10_wrap()
        self.AKQJ10_wrap_with_flush_redraw_flop1 = self.AKQJ10_wrap_generator[2]
        self.AKQJ10_wrap_with_flush_redraw_flop2 = self.AKQJ10_wrap_generator[3]

        self.trips_checker_generator = self.trips_checker()
        self.flopped_trips_with_three_or_more_overcards_flop1 = self.trips_checker_generator[0]
        self.flopped_trips_with_three_or_more_overcards_flop2 = self.trips_checker_generator[1]
        self.flopped_trips_with_less_than_three_overcards_flop1 = self.trips_checker_generator[2]
        self.flopped_trips_with_less_than_three_overcards_flop2 = self.trips_checker_generator[3]
        # Rating trips 6 made
        self.flopped_trips_flop1 = True if (self.flopped_trips_with_three_or_more_overcards_flop1 or self.flopped_trips_with_less_than_three_overcards_flop1) else False
        self.flopped_trips_flop2 = True if (self.flopped_trips_with_three_or_more_overcards_flop2 or self.flopped_trips_with_less_than_three_overcards_flop2) else False

        self.non_nut_wrap_nut_flush_draw_generator = self.non_nut_wrap_nut_flush_draw()
        self.non_nut_wrap_nut_flush_draw_flop1 = self.non_nut_wrap_nut_flush_draw_generator[0]
        self.non_nut_wrap_nut_flush_draw_flop2 = self.non_nut_wrap_nut_flush_draw_generator[1]

        self.nut_flush_draw_and_open_ended_straight_generator = self.nut_flush_draw_and_open_ended_straight()
        self.nut_flush_draw_and_open_ended_straight_flop1 = self.nut_flush_draw_and_open_ended_straight_generator[0]
        self.nut_flush_draw_and_open_ended_straight_flop2 = self.nut_flush_draw_and_open_ended_straight_generator[1]

        # made flush draw 6.75 - had to move down or crashes
        self.nut_flush_draw_any_set_generator = self.nut_flush_draw_any_set()
        self.nut_flush_draw_any_set_flop1 = self.nut_flush_draw_any_set_generator[0]
        self.nut_flush_draw_any_set_flop2 = self.nut_flush_draw_any_set_generator[1]

        # Rated 6.75 (draw)
        #  1) nut flush any wrap   # 2) AKQJ10 wrap with nut flush draw
        #  3) AKQJ10 wrap with top two pair  4) AKQJ10_wrap rainbow board
        self.nut_flush_draw_any_wrap_generator = self.nut_flush_draw_any_wrap()
        self.flopped_nut_flush_draw_any_wrap_flop1 = self.nut_flush_draw_any_wrap_generator[0]
        self.flopped_nut_flush_draw_any_wrap_flop2 = self.nut_flush_draw_any_wrap_generator[1]

        self.AKQJ10_wrap_nut_flush_draw_generator = self.AKQJ10_wrap_nut_flush_draw()
        self.AKQJ10_wrap_nut_flush_draw_flop1 = self.AKQJ10_wrap_nut_flush_draw_generator[0]
        self.AKQJ10_wrap_nut_flush_draw_flop2 = self.AKQJ10_wrap_nut_flush_draw_generator[1]

        self.AKQJ10_wrap_on_rainbow_flop1_board = self.AKQJ10_wrap_generator[0]
        self.AKQJ10_wrap_on_rainbow_flop2_board = self.AKQJ10_wrap_generator[1]

        self.AKQJ10_wrap_top_two_pair_generator = self.AKQJ10_wrap_top_two_pair()
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 = self.AKQJ10_wrap_top_two_pair_generator[0]
        self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 = self.AKQJ10_wrap_top_two_pair_generator[1]

        # Rated 5 (draw)
        # 1) nut wrap on rainbow board  # 2) nut flush draw only (moved higher up)
        # 3) AKQJ10 wrap with no or low flush draw  # 4) any set on a made flush or straight board
        # 5) nut wrap non nut flush draw   # 6) nut wrap on a rainbow or non rainbow flop

        self.AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw = self.AKQJ10_wrap_generator[4]
        self.AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw = self.AKQJ10_wrap_generator[5]

        self.any_set_on_made_flush_straight_board_generator = self.any_set_on_made_flush_straight_board()
        self.any_set_on_made_flush_straight_board_flop1 = self.any_set_on_made_flush_straight_board_generator[0]
        self.any_set_on_made_flush_straight_board_flop2 = self.any_set_on_made_flush_straight_board_generator[1]

        self.nut_wrap_non_nut_flush_draw_generator = self.nut_wrap_non_nut_flush_draw()
        self.nut_wrap_non_nut_flush_draw_flop1 = self.nut_wrap_non_nut_flush_draw_generator[0]
        self.nut_wrap_non_nut_flush_draw_flop2 = self.nut_wrap_non_nut_flush_draw_generator[1]

        self.nut_wrap_flop1 = self.nut_wrap_non_nut_flush_draw_generator[2]
        self.nut_wrap_flop2 = self.nut_wrap_non_nut_flush_draw_generator[3]

        # Rated 4 (draw)
        # 1) trips with overcard on board (and I don't have that overcard)
        # 2) any wrap on rainbow board  # 3) second nut flush draw with two pair or overpair
        # 4) open ended straight draw with overpair  5) any straight or wrap draw
        self.flopped_trips_flop1_with_overcard_on_board = self.trips_checker_generator[4]
        self.flopped_trips_flop2_with_overcard_on_board = self.trips_checker_generator[5]

        self.any_wrap_on_rainbow_board_generator = self.any_wrap_on_rainbow_board()
        self.any_wrap_on_rainbow_board_flop1 = self.any_wrap_on_rainbow_board_generator[0]
        self.any_wrap_on_rainbow_board_flop2 = self.any_wrap_on_rainbow_board_generator[1]

        self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop_generator = self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop()
        self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop1 = self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop_generator[0]
        self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop2 = self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop_generator[1]

        self.open_ended_straight_draw_with_overpair_on_rainbow_flop_generator = self.open_ended_straight_draw_with_overpair_on_rainbow_flop()
        self.open_ended_straight_draw_with_overpair_on_rainbow_flop1 = self.open_ended_straight_draw_with_overpair_on_rainbow_flop_generator[0]
        self.open_ended_straight_draw_with_overpair_on_rainbow_flop2 = self.open_ended_straight_draw_with_overpair_on_rainbow_flop_generator[1]

        # Rated 4, just need to be lower down as it references other things
        self.any_straight_or_wrap_draw_generator = self.any_straight_or_wrap_draw()
        self.any_straight_or_wrap_draw_flop1 = self.any_straight_or_wrap_draw_generator[0]
        self.any_straight_or_wrap_draw_flop2 = self.any_straight_or_wrap_draw_generator[1]

        # What flush draw do I have: first, second, third or baby?
        self.how_nutted_is_my_flush_generator = self.how_nutted_is_my_flush()
        self.how_nutted_is_my_flush_flop1 = self.how_nutted_is_my_flush_generator[0]
        self.how_nutted_is_my_flush_flop2 = self.how_nutted_is_my_flush_generator[1]

        self.flopped_nut_straight_generator = self.flopped_nut_straight()
        self.flopped_nut_straight_flop1 = self.flopped_nut_straight_generator[0]
        self.flopped_nut_straight_flop2 = self.flopped_nut_straight_generator[1]

    def both_flop_combination_rating_check(self, hand_ratings_flop1_made, hand_ratings_flop2_made,
                                           hand_ratings_flop1_draw, hand_ratings_flop2_draw):
        """
        There are some hands where it is not really possible to rate one hand e.g. a 7 like top set on dry board
        to say 'bet regardless', without knowing you are not dead on the other board!!!

        1) top set on dry board + I have nothing on other board but it is not completed.
        And either I have something small rated on other board, or I have top pair or overpair on other board.

        2) if I have top two pair on one board that is dry or one toned (flush),
        and two pair on both board with one of the pairs being top pair.
        Where both top pairs are at least A,K or Q.

        2.5) I have an ace in my hand and there is one ace on each flop, and I have top two pair on at least one board.
        Nothing is completed on either boards.

        3) Where I have nut wrap on one board and straight draw/wrap on other and the straight/wrap cards overlap.
        In particular the middle of the wrap card overlaps with the other straight/wrap card on other flop.
        e.g. flop1 J 9 , flop2 7 8  -> I have 9 10 J Q in my hand.
        The 9 10 J wrap on flop2, and Q 10 straight on flop1, the 10 overlaps; it is the middle card of the
        wrap, so it qualifies.
        (I need to have the overlapping card 10 in my hand***)
        (I thought middle and top, but I think for it to be truly connected it should be middle only; will code
        middle top overlap cards for now)
        ALSO, I have flush draw, set or two pair. One of these three things on both boards.

        4) self.same_nut_flush_draw_on_both_flop1_and_flop2

        5) Similar to 3, but I have high wrap and flush cards and pairs across both boards.
        - One board: top and bottom pair Q high, with KK overpair, second nut flush draw K high.
        - Other board: Nut wrap draw KQ10 and Q high flush draw and KK overpair to board.
        I think overpair is a bonus, nut don't code it, code others though.
        Make it at least third nut flush draws for both flops, two pair one high card or a set, and nut wrap high wrap,
        where highest wrap card is at least Q.
        (I want to have a nut wrap on at least one of the flops)

        6) I have the nut straight on one board (closed straight), and TOP two pair on other board where the board is one-toned
        straight or flush; AND crucially, where one of my straight making cards consists of one of the
        two pairs. I think this is important because it removed the likelihood of opp having the nut straight!!

        7) I have nut AKQJ10 straight on one board, and the two cards that I have that complete that straight
        is two pair on other flop, where no flush or board pair on other board.
        N.B. the AKQJ10 straight in the screenshot is complete on the board where I have two pair, but
        it is unlikely that other player has both, so you should definitely at least bet.
        Rating this a 6.5 / 6

        8) I have nut straight (closed) on one board.
        And the two straight making cards make up the nut wrap on the other board.
        I would want at least one of these boards to NOT have the flush draw. Otherwise equity is TOO close.
        (Nah, for now just bet it, later on I can add the condition that one board should be non-flush at least)

        9) Nut house on one board J J 5 flop and i have J 5, and nothing completed on other flop.
        Rate it 6.5 / 6
        Maybe second 9.5 Scenario if it is closed like Q Q J and i have Q J then get it in.

        10) AKQJ10 wrap with nut flush draw and on other board rainbow board top two pair jacks plus for top two pair.
        (doing 7 + 4, maybe I shouldn't get this in on the flop, and should be 6.5/6 but lets see)

        10.5) AKQJ10 wrap on rainbow board, and top two pair on other board where it is in AKQJ10.
        OR
        10.5) AKQJ10 wrap on rainbow board, over pair on other board other board nothing is completed on this other board.

        11) Top set nothing completed one board and nut flush draw on other board.

        12) I have top set or some set and AKQJ10 straight completed, and I have that straight.
        Other board is not completed.
        Rate it 6.5/6

        13) More of an exploit, but not quite because equity I'm doing well.
        I have some set on one board (straight completed) and nut flush draw on other board where straight not completed.
        I am last or second last to act and checked to me.
        Rate it 6.5/6

        14) I have a set of aces with straight completed on one board and on other I have
            nut flush draw only with aces (i.e. overpair) with nothing completed.

        """
        flop1_nothing_completed = True if (not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1) else False
        flop2_nothing_completed = True if (not self.is_board_paired_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_straight_completed_on_flop2) else False
        flop1_weak_made_stuff_or_draw = True if any([self.any_straight_or_wrap_draw_flop1, self.any_flush_draw_flop1,
                                                     self.any_two_pair_flop1, self.flopped_any_set_nothing_completed_flop1,
                                                     self.over_pair_non_completed_flop1]) else False
        flop2_weak_made_stuff_or_draw = True if any([self.any_straight_or_wrap_draw_flop2, self.any_flush_draw_flop2,
                                                     self.any_two_pair_flop2, self.flopped_any_set_nothing_completed_flop2,
                                                     self.over_pair_non_completed_flop2]) else False

        call_bet_or_bet_if_checked_to_me = False
        bet_get_it_in = False

        # 1)
        if self.flopped_top_set_no_made_flush_straight_flop1 and (self.dry_flop1 or self.one_toned_flop1):
            if flop2_weak_made_stuff_or_draw or (self.nothing_completed_flop2 and (self.flop2_nums[0] in self.num_list or self.overpair_on_flop2)):
                call_bet_or_bet_if_checked_to_me = True
            # if I have nothing on other board, play it as a call if someone bet or bet if no one bets.
            call_bet_or_bet_if_checked_to_me = True
        if self.flopped_top_set_no_made_flush_straight_flop2 and (self.dry_flop2 or self.one_toned_flop2):
            if flop1_weak_made_stuff_or_draw or (self.nothing_completed_flop1 and (self.flop1_nums[0] in self.num_list or self.overpair_on_flop1)):
                call_bet_or_bet_if_checked_to_me = True

        # 2)
        if self.flopped_top_two_pair_on_flop1 and self.flop1_nums[0] in (14,13,12):
            if self.dry_flop1 or self.is_flush_draw_on_flop1 and not self.two_card_straight_draw_combi_flop1:
                if self.any_two_pair_flop2 and self.flop2_nums[0] in self.num_list and not self.two_card_straight_draw_combi_flop2:
                    call_bet_or_bet_if_checked_to_me = True
        if self.flopped_top_two_pair_on_flop2 and self.flop2_nums[0] in (14,13,12):
            if self.dry_flop2 or self.is_flush_draw_on_flop2 and not self.two_card_straight_draw_combi_flop2:
                if self.any_two_pair_flop1 and self.flop1_nums[0] in self.num_list and not not self.two_card_straight_draw_combi_flop1:
                    call_bet_or_bet_if_checked_to_me = True

        # 2.5)
        if 14 in self.num_list and 14 in self.flop1_nums and 14 in self.flop2_nums:
            if flop1_nothing_completed and flop2_nothing_completed:
                if self.flopped_top_two_pair_on_flop1 or self.flopped_top_two_pair_on_flop2:
                    # GET this in??
                    call_bet_or_bet_if_checked_to_me = True

        # 3)
        flop1_condition = [self.dry_flop1, self.any_flush_draw_flop1, self.flopped_any_set_flop1, self.any_two_pair_flop1]
        flop2_condition = [self.dry_flop2, self.any_flush_draw_flop2, self.flopped_any_set_flop2, self.any_two_pair_flop2]
        if self.wrap_condition_for_very_connected_board:
            if any(flop1_condition) and any(flop2_condition):
                bet_get_it_in = True

        # 4)
        if self.same_nut_flush_draw_on_both_flop1_and_flop2:
            call_bet_or_bet_if_checked_to_me = True

        # 5) very connected hands (high cards; flush plus wrap or pairs/sets)
        if self.how_nutted_is_my_flush_flop1 in ('first', 'second', 'third') and self.how_nutted_is_my_flush_flop2 in ('first', 'second', 'third'):
            flop1_nut_wrap_condition_satisfied = False
            flop2_nut_wrap_condition_satisfied = False
            # check nut wrap on at least one of the flops
            if self.three_card_wrap_combis_on_flop1:
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]):
                    flop1_nut_wrap_condition_satisfied = True
            if self.three_card_wrap_combis_on_flop2:
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]):
                    flop2_nut_wrap_condition_satisfied = True
            if flop1_nut_wrap_condition_satisfied:
                if self.flopped_any_set_flop2 or self.any_two_pair_flop2 and self.flop2[0][0] in self.num_list and self.nothing_completed_flop2:
                    bet_get_it_in = True
            if flop2_nut_wrap_condition_satisfied:
                if self.flopped_any_set_flop1 or self.any_two_pair_flop1 and self.flop1[0][0] in self.num_list and self.nothing_completed_flop1:
                    bet_get_it_in = True

        # 6)
        if self.open_or_closed_straight_flop1 == 'C' and self.flopped_nut_straight_flop1:
            if any(card in self.top_two_pair_cards_flop2 for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                if self.one_toned_flop2:
                    call_bet_or_bet_if_checked_to_me = True
        if self.open_or_closed_straight_flop2 == 'C' and self.flopped_nut_straight_flop2:
            if any(card in self.top_two_pair_cards_flop1 for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                if self.one_toned_flop1:
                    call_bet_or_bet_if_checked_to_me = True

        # 7)
        if self.nut_straight_with_AKQJ10_rainbow_flop1 and self.flopped_top_two_pair_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_board_paired_on_flop2:
            # Just an FYI nut AKQJ10 is rated 6.75, but two pair is not rated
            call_bet_or_bet_if_checked_to_me = True
        if self.nut_straight_with_AKQJ10_rainbow_flop2 and self.flopped_top_two_pair_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_board_paired_on_flop1:
            # Just an FYI nut AKQJ10 is rated 6.75, but two pair is not rated
            call_bet_or_bet_if_checked_to_me = True

        # 8)
        if self.open_or_closed_straight_flop1 == 'C' and self.flopped_nut_straight_flop1 and self.nut_wrap_flop2:
            if all(card in self.three_card_wrap_combis_on_flop1[0] for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                call_bet_or_bet_if_checked_to_me = True
        if self.open_or_closed_straight_flop2 == 'C' and self.flopped_nut_straight_flop2 and self.nut_wrap_flop1:
            if all(card in self.three_card_wrap_combis_on_flop2[0] for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                call_bet_or_bet_if_checked_to_me = True

        # 9)
        if self.nut_house_on_flop1:
            if flop2_nothing_completed:
                call_bet_or_bet_if_checked_to_me = True
            if flop2_weak_made_stuff_or_draw:
                call_bet_or_bet_if_checked_to_me = True
        if self.nut_house_on_flop2:
            if flop1_nothing_completed:
                call_bet_or_bet_if_checked_to_me = True
            if flop1_weak_made_stuff_or_draw:
                call_bet_or_bet_if_checked_to_me = True

        # 10)
        if self.AKQJ10_wrap_with_flush_redraw_flop1 and self.flopped_nut_flush_draw_flop1:
            if self.flopped_top_two_pair_on_flop2 and all(card in [14, 13, 12, 11] for card in self.top_two_pair_cards_flop2):
                # I believe get it in.
                bet_get_it_in = True
        if self.AKQJ10_wrap_with_flush_redraw_flop2 and self.flopped_nut_flush_draw_flop2:
            if self.flopped_top_two_pair_on_flop1 and all(card in [14, 13, 12, 11] for card in self.top_two_pair_cards_flop1):
                # I believe get it in.
                bet_get_it_in = True

        # 10.5
        if (self.AKQJ10_wrap_on_rainbow_flop1_board and self.top_two_pair_cards_flop2) or (self.AKQJ10_wrap_on_rainbow_flop2_board and self.top_two_pair_cards_flop1):
            bet_get_it_in = True
        # similar to 10.5
        if (self.AKQJ10_wrap_on_rainbow_flop1_board and self.over_pair_non_completed_flop2) or (self.AKQJ10_wrap_on_rainbow_flop2_board and self.over_pair_non_completed_flop1):
            call_bet_or_bet_if_checked_to_me = True

        # 11)
        if self.flopped_top_set_no_made_flush_straight_flop1 and self.flopped_nut_flush_draw_flop2:
            bet_get_it_in = True
        if self.flopped_top_set_no_made_flush_straight_flop2 and self.flopped_nut_flush_draw_flop1:
            bet_get_it_in = True

        # 12)
        if self.flopped_any_set_flop1 and self.nut_straight_with_AKQJ10_rainbow_flop1 or self.nut_straight_with_AKQJ10_non_rainbow_flop1:
            if self.nothing_completed_flop2:
                call_bet_or_bet_if_checked_to_me = True
        if self.flopped_any_set_flop2 and self.nut_straight_with_AKQJ10_rainbow_flop2 or self.nut_straight_with_AKQJ10_non_rainbow_flop2:
            if self.nothing_completed_flop1:
                call_bet_or_bet_if_checked_to_me = True

        # 13)
        if self.my_position in (5,6):
            if self.flopped_any_set_flop1 and self.nut_flush_draw_flop2:
                call_bet_or_bet_if_checked_to_me = True
        if self.my_position in (5,6):
            if self.flopped_any_set_flop2 and self.nut_flush_draw_flop1:
                call_bet_or_bet_if_checked_to_me = True

        if bet_get_it_in:
            print('A scenario in both_hands was met and we are BET/GETTING IT IN')
            logger.info('A scenario in both_hands was met and we are BET/GETTING IT IN')
            return 7, 4, hand_ratings_flop1_draw, hand_ratings_flop2_draw
        elif call_bet_or_bet_if_checked_to_me:
            print('A scenario in both_hands was met and we are BET/CALLING')
            logger.info('A scenario in both_hands was met and we are BET/CALLING')
            return 6, 6.5, hand_ratings_flop1_draw, hand_ratings_flop2_draw

        return hand_ratings_flop1_made, hand_ratings_flop2_made, hand_ratings_flop1_draw, hand_ratings_flop2_draw

    def my_hand_ratings_on_both_flops(self):
        """
        This function will hold a dictionary of hand rating to hands that are in that rating.

        Note that the dictionary consists of the rating as the key, and the values of each rating is a dictionary of tuples,
        where the first item in the tuple is a string representation of the hand in that rating and the second item
        will be True or False to indicate whether we have that in our hand.

        STRATEGY SUMMARY:
        - 7 bet regardless of other hand
        - 6.75 + 5.5 or above - bet
        - Both 6’s - bet
        - Both 5.5, call a bet if 1) I am in position; no one to act ahead of me 2) it is only bet and not 3-bet 3) SPR is >= 3. Being last to act is big.
        - Check fold anything less
        """

        hand_ratings_flop1_made = dict()
        hand_ratings_flop2_made = dict()
        hand_ratings_flop1_draw = dict()
        hand_ratings_flop2_draw = dict()

        # MADE HANDS FLOP1
        hand_ratings_flop1_made[7] = True if any([self.overhouse_on_flop1,
                                                  self.flopped_nut_flush_on_flop1,
                                                  self.flopped_quads_flop1,
                                                  self.flopped_straight_flush_on_either_flops]) else False
        hand_ratings_flop1_made[6.75] = True if any([self.flopped_top_set_no_made_flush_straight_flop1,
                                                     self.flopped_nut_straight_with_house_or_flush_redraw_flop1,
                                                     self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1,
                                                     self.nut_house_on_flop1,
                                                     self.nut_straight_with_AKQJ10_rainbow_flop1,
                                                     self.nut_flush_draw_any_set_flop1]) else False
        hand_ratings_flop1_made[6] = True if any([self.nut_straight_with_AKQJ10_non_rainbow_flop1,
                                                  self.flopped_house_with_overhouse_avail_flop1,
                                                  self.nut_straight_on_closed_rainbow_board_flop1,
                                                  self.middle_set_with_nut_wrap_rainbow_board_flop1,
                                                  self.middle_set_with_nut_wrap_non_rainbow_board_flop1,
                                                  self.flopped_underhouse_flop1,
                                                  self.flopped_any_set_nothing_completed_flop1,
                                                  self.flopped_trips_flop1,
                                                  self.flopped_top_two_pair_with_nut_flush_draw_flop1,
                                                  self.nut_straight_on_closed_non_rainbow_board_flop1,
                                                  self.nut_straight_on_any_board_flop1,
                                             ]) else False
        hand_ratings_flop1_made[5.5] = True if any([self.flopped_any_non_nut_straight_flop1,
                                                    self.top_two_pair_ace_or_king_with_at_least_8_flop1]) else False

        # MADE HANDS FLOP2
        hand_ratings_flop2_made[7] = True if any([self.overhouse_on_flop2,
                                                  self.flopped_nut_flush_on_flop2,
                                                  self.flopped_quads_flop2,
                                                  self.flopped_straight_flush_on_either_flops]) else False
        hand_ratings_flop2_made[6.75] = True if any([self.flopped_top_set_no_made_flush_straight_flop2,
                                                     self.flopped_nut_straight_with_house_or_flush_redraw_flop2,
                                                     self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2,
                                                     self.nut_house_on_flop2,
                                                     self.nut_straight_with_AKQJ10_rainbow_flop2,
                                                     self.nut_flush_draw_any_set_flop2]) else False
        hand_ratings_flop2_made[6] = True if any([self.nut_straight_with_AKQJ10_non_rainbow_flop2,
                                                  self.flopped_house_with_overhouse_avail_flop2,
                                                  self.nut_straight_on_closed_rainbow_board_flop2,
                                                  self.middle_set_with_nut_wrap_rainbow_board_flop2,
                                                  self.middle_set_with_nut_wrap_non_rainbow_board_flop2,
                                                  self.flopped_underhouse_flop2,
                                                  self.flopped_any_set_nothing_completed_flop2,
                                                  self.flopped_trips_flop2,
                                                  self.flopped_top_two_pair_with_nut_flush_draw_flop2,
                                                  self.nut_straight_on_closed_non_rainbow_board_flop2,
                                                  self.nut_straight_on_any_board_flop2,
                                             ]) else False
        hand_ratings_flop2_made[5.5] = True if any([self.flopped_any_non_nut_straight_flop2,
                                                    self.top_two_pair_ace_or_king_with_at_least_8_flop2]) else False

        # DRAW HANDS FLOP1
        hand_ratings_flop1_draw[6.75] = True if any([self.flopped_nut_flush_draw_any_wrap_flop1,
                                                     self.AKQJ10_wrap_nut_flush_draw_flop1,
                                                     self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1,
                                                     self.AKQJ10_wrap_on_rainbow_flop1_board
                                                     ]) else False
        hand_ratings_flop1_draw[6] = True if any([self.AKQJ10_wrap_with_flush_redraw_flop1,
                                                  self.flopped_trips_with_three_or_more_overcards_flop1,
                                                  self.flopped_trips_with_less_than_three_overcards_flop1,
                                                  self.non_nut_wrap_nut_flush_draw_flop1,
                                                  self.nut_wrap_non_nut_flush_draw_flop1,
                                                  self.nut_flush_draw_and_open_ended_straight_flop1,
                                                  self.flopped_nut_wrap_on_rainbow_board_flop1,
                                                  self.flopped_any_wrap_on_rainbow_board_flop1,
                                                  self.flopped_trips_flop2,
                                             ]) else False
        hand_ratings_flop1_draw[5.5] = True if any([self.nut_flush_draw_flop1,
                                                    self.flopped_second_nut_flush_draw_flop1,
                                                    self.AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw,
                                                    self.any_set_on_made_flush_straight_board_flop1,
                                                    self.nut_wrap_flop1]) else False

        hand_ratings_flop1_draw[4] = True if any([self.flopped_trips_flop1_with_overcard_on_board,
                                                  self.any_wrap_on_rainbow_board_flop1,
                                                  self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop1,
                                                  self.open_ended_straight_draw_with_overpair_on_rainbow_flop1,
                                                  self.any_straight_or_wrap_draw_flop1]) else False

        # DRAW HANDS FLOP2
        hand_ratings_flop2_draw[6.75] = True if any([self.flopped_nut_flush_draw_any_wrap_flop2,
                                                     self.AKQJ10_wrap_nut_flush_draw_flop2,
                                                     self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2,
                                                     self.AKQJ10_wrap_on_rainbow_flop2_board,
                                                     ]) else False
        hand_ratings_flop2_draw[6] = True if any([self.AKQJ10_wrap_with_flush_redraw_flop2,
                                                  self.flopped_trips_with_three_or_more_overcards_flop2,
                                                  self.flopped_trips_with_less_than_three_overcards_flop2,
                                                  self.nut_wrap_non_nut_flush_draw_flop2,
                                                  self.non_nut_wrap_nut_flush_draw_flop2,
                                                  self.flopped_nut_wrap_on_rainbow_board_flop2,
                                                  self.flopped_any_wrap_on_rainbow_board_flop2,
                                             ]) else False
        hand_ratings_flop2_draw[5.5] = True if any([
                                                    self.nut_flush_draw_flop2,
                                                    self.flopped_second_nut_flush_draw_flop2,
                                                    self.AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw,
                                                    self.any_set_on_made_flush_straight_board_flop2,
                                                    self.nut_wrap_flop2,
                                                    self.nut_flush_draw_and_open_ended_straight_flop2,
                                                    ]) else False

        hand_ratings_flop2_draw[4] = True if any([self.flopped_trips_flop2_with_overcard_on_board,
                                                  self.any_wrap_on_rainbow_board_flop2,
                                                  self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop2,
                                                  self.open_ended_straight_draw_with_overpair_on_rainbow_flop2,
                                                  self.any_straight_or_wrap_draw_flop2]) else False

        self.both_flop_combination_rating_check(hand_ratings_flop1_made, hand_ratings_flop2_made, hand_ratings_flop1_draw, hand_ratings_flop2_draw)

        what_I_hit_on_flop_for_logger_only = {
            # MADE hands flop1
            'overhouse_on_flop1': True if self.overhouse_on_flop1 else False,
            'flopped_nut_flush_on_flop1': True if self.flopped_nut_flush_on_flop1 else False,
            'flopped_quads_flop1': True if self.flopped_quads_flop1 else False,
            'flopped_straight_flush_on_either_flops': True if self.flopped_straight_flush_on_either_flops else False,
            'flopped_top_set_no_made_flush_straight_flop1': True if self.flopped_top_set_no_made_flush_straight_flop1 else False,
            'flopped_nut_straight_with_house_or_flush_redraw_flop1': True if self.flopped_nut_straight_with_house_or_flush_redraw_flop1 else False,
            'flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1': True if self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 else False,
            'nut_house_on_flop1': True if self.nut_house_on_flop1 else False,
            'nut_straight_with_AKQJ10_rainbow_flop1': True if self.nut_straight_with_AKQJ10_rainbow_flop1 else False,
            'nut_straight_with_AKQJ10_non_rainbow_flop1': True if self.nut_straight_with_AKQJ10_non_rainbow_flop1 else False,
            'flopped_house_with_overhouse_avail_flop1': True if self.flopped_house_with_overhouse_avail_flop1 else False,
            'nut_straight_on_closed_rainbow_board_flop1': True if self.nut_straight_on_closed_rainbow_board_flop1 else False,
            'middle_set_with_nut_wrap_rainbow_board_flop1': True if self.middle_set_with_nut_wrap_rainbow_board_flop1 else False,
            'middle_set_with_nut_wrap_non_rainbow_board_flop1': True if self.middle_set_with_nut_wrap_non_rainbow_board_flop1 else False,
            'flopped_underhouse_flop1': True if self.flopped_underhouse_flop1 else False,
            'flopped_trips_flop1': True if self.flopped_trips_flop1 else False,
            'flopped_top_two_pair_with_nut_flush_draw_flop1': True if self.flopped_top_two_pair_with_nut_flush_draw_flop1 else False,
            'flopped_any_set_nothing_completed_flop1': True if self.flopped_any_set_nothing_completed_flop1 else False,
            'nut_straight_on_closed_non_rainbow_board_flop1': True if self.nut_straight_on_closed_non_rainbow_board_flop1 else False,
            'nut_straight_on_any_board_flop1': True if self.nut_straight_on_any_board_flop1 else False,
            'flopped_any_non_nut_straight_flop1': True if self.flopped_any_non_nut_straight_flop1 else False,
            'top_two_pair_ace_or_king_with_at_least_8_flop1': True if self.top_two_pair_ace_or_king_with_at_least_8_flop1 else False,
            'nut_flush_draw_any_set_flop1': True if self.nut_flush_draw_any_set_flop1 else False,
            'flopped_top_two_pair_jacks_plus_on_rainbow_flop1': True if self.flopped_top_two_pair_jacks_plus_on_rainbow_flop1 else False,
            # MADE hands flop2
            'overhouse_on_flop2': True if self.overhouse_on_flop2 else False,
            'flopped_nut_flush_on_flop2': True if self.flopped_nut_flush_on_flop2 else False,
            'flopped_quads_flop2': True if self.flopped_quads_flop2 else False,
            'flopped_top_set_no_made_flush_straight_flop2': True if self.flopped_top_set_no_made_flush_straight_flop2 else False,
            'flopped_nut_straight_with_house_or_flush_redraw_flop2': True if self.flopped_nut_straight_with_house_or_flush_redraw_flop2 else False,
            'flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2': True if self.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 else False,
            'nut_house_on_flop2': True if self.nut_house_on_flop2 else False,
            'nut_straight_with_AKQJ10_rainbow_flop2': True if self.nut_straight_with_AKQJ10_rainbow_flop2 else False,
            'nut_straight_with_AKQJ10_non_rainbow_flop2': True if self.nut_straight_with_AKQJ10_non_rainbow_flop2 else False,
            'flopped_house_with_overhouse_avail_flop2': True if self.flopped_house_with_overhouse_avail_flop2 else False,
            'nut_straight_on_closed_rainbow_board_flop2': True if self.nut_straight_on_closed_rainbow_board_flop2 else False,
            'middle_set_with_nut_wrap_rainbow_board_flop2': True if self.middle_set_with_nut_wrap_rainbow_board_flop2 else False,
            'middle_set_with_nut_wrap_non_rainbow_board_flop2': True if self.middle_set_with_nut_wrap_non_rainbow_board_flop2 else False,
            'flopped_any_set_nothing_completed_flop2': True if self.flopped_any_set_nothing_completed_flop2 else False,
            'flopped_underhouse_flop2': True if self.flopped_underhouse_flop2 else False,
            'flopped_trips_flop2': True if self.flopped_trips_flop2 else False,
            'flopped_top_two_pair_with_nut_flush_draw_flop2': True if self.flopped_top_two_pair_with_nut_flush_draw_flop2 else False,
            'nut_straight_on_closed_non_rainbow_board_flop2': True if self.nut_straight_on_closed_non_rainbow_board_flop2 else False,
            'nut_straight_on_any_board_flop2': True if self.nut_straight_on_any_board_flop2 else False,
            'flopped_any_non_nut_straight_flop2': True if self.flopped_any_non_nut_straight_flop2 else False,
            'top_two_pair_ace_or_king_with_at_least_8_flop2': True if self.top_two_pair_ace_or_king_with_at_least_8_flop2 else False,
            'nut_flush_draw_any_set_flop2': True if self.nut_flush_draw_any_set_flop2 else False,
            'flopped_top_two_pair_jacks_plus_on_rainbow_flop2': True if self.flopped_top_two_pair_jacks_plus_on_rainbow_flop2 else False,

            # DRAW hands flop1
            'flopped_nut_flush_draw_any_wrap_flop1': True if self.flopped_nut_flush_draw_any_wrap_flop1 else False,
            'AKQJ10_wrap_nut_flush_draw_flop1': True if self.AKQJ10_wrap_nut_flush_draw_flop1 else False,
            'AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1': True if self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop1 else False,
            'AKQJ10_wrap_on_rainbow_flop1_board': True if self.AKQJ10_wrap_on_rainbow_flop1_board else False,
            'AKQJ10_wrap_with_flush_redraw_flop1': True if self.AKQJ10_wrap_with_flush_redraw_flop1 else False,
            'flopped_trips_with_three_or_more_overcards_flop1': True if self.flopped_trips_with_three_or_more_overcards_flop1 else False,
            'flopped_trips_with_less_than_three_overcards_flop1': True if self.flopped_trips_with_less_than_three_overcards_flop1 else False,
            'non_nut_wrap_nut_flush_draw_flop1': True if self.non_nut_wrap_nut_flush_draw_flop1 else False,
            'flopped_nut_wrap_on_rainbow_board_flop1': True if self.flopped_nut_wrap_on_rainbow_board_flop1 else False,
            'flopped_any_wrap_on_rainbow_board_flop1': True if self.flopped_any_wrap_on_rainbow_board_flop1 else False,
            'nut_flush_draw_flop1': True if self.nut_flush_draw_flop1 else False,
            'AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw': True if self.AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw else False,
            'any_set_on_made_flush_straight_board_flop1': True if self.any_set_on_made_flush_straight_board_flop1 else False,
            'nut_wrap_non_nut_flush_draw_flop1': True if self.nut_wrap_non_nut_flush_draw_flop1 else False,
            'nut_wrap_flop1': True if self.nut_wrap_flop1 else False,
            'flopped_trips_flop1_with_overcard_on_board': True if self.flopped_trips_flop1_with_overcard_on_board else False,
            'any_wrap_on_rainbow_board_flop1': True if self.any_wrap_on_rainbow_board_flop1 else False,
            'second_nut_flush_draw_with_two_pair_or_overpair_on_flop1': True if self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop1 else False,
            'open_ended_straight_draw_with_overpair_on_rainbow_flop1': True if self.open_ended_straight_draw_with_overpair_on_rainbow_flop1 else False,
            'any_straight_or_wrap_draw_flop1': True if self.any_straight_or_wrap_draw_flop1 else False,

            # DRAW hands flop2
            'flopped_nut_flush_draw_any_wrap_flop2': True if self.flopped_nut_flush_draw_any_wrap_flop2 else False,
            'AKQJ10_wrap_nut_flush_draw_flop2': True if self.AKQJ10_wrap_nut_flush_draw_flop2 else False,
            'AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2': True if self.AKQJ10_wrap_top_two_pair_or_two_pair_with_top_pair_flop2 else False,
            'AKQJ10_wrap_on_rainbow_flop2_board': True if self.AKQJ10_wrap_on_rainbow_flop2_board else False,
            'AKQJ10_wrap_with_flush_redraw_flop2': True if self.AKQJ10_wrap_with_flush_redraw_flop2 else False,
            'flopped_trips_with_three_or_more_overcards_flop2': True if self.flopped_trips_with_three_or_more_overcards_flop2 else False,
            'flopped_trips_with_less_than_three_overcards_flop2': True if self.flopped_trips_with_less_than_three_overcards_flop2 else False,
            'non_nut_wrap_nut_flush_draw_flop2': True if self.non_nut_wrap_nut_flush_draw_flop2 else False,
            'flopped_nut_wrap_on_rainbow_board_flop2': True if self.flopped_nut_wrap_on_rainbow_board_flop2 else False,
            'nut_flush_draw_flop2': True if self.nut_flush_draw_flop2 else False,
            'AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw': True if self.AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw else False,
            'any_set_on_made_flush_straight_board_flop2': True if self.any_set_on_made_flush_straight_board_flop2 else False,
            'nut_wrap_non_nut_flush_draw_flop2': True if self.nut_wrap_non_nut_flush_draw_flop2 else False,
            'flopped_any_wrap_on_rainbow_board_flop2': True if self.flopped_any_wrap_on_rainbow_board_flop2 else False,
            'nut_wrap_flop2': True if self.nut_wrap_flop2 else False,
            'flopped_trips_flop2_with_overcard_on_board': True if self.flopped_trips_flop2_with_overcard_on_board else False,
            'any_wrap_on_rainbow_board_flop2': True if self.any_wrap_on_rainbow_board_flop2 else False,
            'second_nut_flush_draw_with_two_pair_or_overpair_on_flop2': True if self.second_nut_flush_draw_with_two_pair_or_overpair_on_flop2 else False,
            'open_ended_straight_draw_with_overpair_on_rainbow_flop2': True if self.open_ended_straight_draw_with_overpair_on_rainbow_flop2 else False,
            'any_straight_or_wrap_draw_flop2': True if self.any_straight_or_wrap_draw_flop2 else False,
        }

        if not any([hand for hand in what_I_hit_on_flop_for_logger_only]):
            print('I hit nothing on flop from main equity hand rating')
            logger.info('I hit nothing on flop from main equity hand rating')
        else:
            for hand in what_I_hit_on_flop_for_logger_only:
                if what_I_hit_on_flop_for_logger_only[hand]:
                    print(f'I hit the following on the flop: {hand}')
                    logger.info(f'I hit the following on the flop: {hand}')


        # N.B the above hand_ratings_flop1_made looks like {7: True, 6.75: False, 6: True, 5: True}
        max_hand_ratings_flop1_made = max([hand_rating for hand_rating in hand_ratings_flop1_made if hand_ratings_flop1_made[hand_rating]] + [0])
        max_hand_ratings_flop2_made = max([hand_rating for hand_rating in hand_ratings_flop2_made if hand_ratings_flop2_made[hand_rating]] + [0])
        max_hand_ratings_flop1_draw = max([hand_rating for hand_rating in hand_ratings_flop1_draw if hand_ratings_flop1_draw[hand_rating]] + [0])
        max_hand_ratings_flop2_draw = max([hand_rating for hand_rating in hand_ratings_flop2_draw if hand_ratings_flop2_draw[hand_rating]] + [0])

        print(f'max_hand_ratings_flop1_made is: {max_hand_ratings_flop1_made} and max_hand_ratings_flop2_made is: {max_hand_ratings_flop2_made}')
        logger.info(f'max_hand_ratings_flop1_made is: {max_hand_ratings_flop1_made} and max_hand_ratings_flop2_made is: {max_hand_ratings_flop2_made}')
        print(f'max_hand_ratings_flop1_draw is: {max_hand_ratings_flop1_draw} and max_hand_ratings_flop2_draw is: {max_hand_ratings_flop2_draw}')
        logger.info(f'max_hand_ratings_flop1_draw is: {max_hand_ratings_flop1_draw} and max_hand_ratings_flop2_draw is: {max_hand_ratings_flop2_draw}')

        """
        BELOW COMMENTS ARE MY THOUGHTS ON HOW TO DEAL WITH 3-BETS (I'll assume they will go all-in in this case), 
        where I could be dead on one board and how to proceed.
        """
        # in double board, it is worth checking that when it has been three bet if I could be dead on one board,
        # if so, fold, even if I have current nuts on other board, because I'm getting rolled.
        # I'll assume that if one board is completed like a flush completed and it is three bet, and
        # I don't have the nut flush for example, then someone has it.
        # N.B!!!!!!
        # AFTER SOME THOUGHT:
        # I don't need a special flag if it has been three-bet.
        # If you think about it, I can only be dead on flops where the flop is COMPLETED, like if the flush
        # is completed of if the board is paired - in which case my rating would be 0 on that board.

        # So in the analyse flop function, I can write it such that if it has been three-bet, then only continue
        # if my rating on BOTH boards is high enough.
        # OR if my rating is a 7 on one board.

        return max_hand_ratings_flop1_made, max_hand_ratings_flop2_made, max_hand_ratings_flop1_draw, max_hand_ratings_flop2_draw

    def paired_nums_in_my_hand(self):
        """Returns a list of the nums that are paired in my hands, e.g. [10 9 8 7 7 6] -> [7]"""
        count_of_each_nums_in_num_list = Counter(self.num_list)  # Counter(10: 2, 7: 1, 4: 1})
        return [card for card in count_of_each_nums_in_num_list if count_of_each_nums_in_num_list[card] >= 2]

    def over_pair_non_completed_flop(self):
        overpair_on_non_completed_flop1 = True if any(num > self.flop1_nums[0] for num in self.list_of_nums_pairs_in_my_hand) and self.nothing_completed_flop1 else False
        overpair_on_non_completed_flop2 = True if any(num > self.flop2_nums[0] for num in self.list_of_nums_pairs_in_my_hand) and self.nothing_completed_flop2 else False

        return overpair_on_non_completed_flop1, overpair_on_non_completed_flop2


    def helper_flopped_nut_flush_draw(self):
        """
        This function will return if :
        I have the nut flush draw or the second nut flush draw.
        """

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
        flopped_set_flop1 = None
        flopped_set_flop2 = None
        if self.num_list.count(self.flop1_nums[0]) >= 2:
            flopped_set_flop1 = 'top'
        elif self.num_list.count(self.flop1_nums[1]) >= 2:
            flopped_set_flop1 = 'middle'
        elif self.num_list.count(self.flop1_nums[2]) >= 2:
            flopped_set_flop1 = 'bottom'
        if self.num_list.count(self.flop2_nums[0]) >= 2:
            flopped_set_flop2 = 'top'
        elif self.num_list.count(self.flop2_nums[1]) >= 2:
            flopped_set_flop2 = 'middle'
        elif self.num_list.count(self.flop2_nums[2]) >= 2:
            flopped_set_flop2 = 'bottom'

        # Special case - if I have AKK in my hand and on the flop there is AKx
        # I will consider this top set
        if 14 in self.flop1_nums and 13 in self.flop1_nums:
            if 14 in self.num_list and self.num_list.count(13) >= 2:
                flopped_set_flop1 = 'top'
        if 14 in self.flop2_nums and 13 in self.flop2_nums:
            if 14 in self.num_list and self.num_list.count(13) >= 2:
                flopped_set_flop2 = 'top'

        return flopped_set_flop1, flopped_set_flop2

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
        nut_flush_draw_any_set_flop1 = True if self.nut_flush_draw_flop1 and self.flopped_any_set_flop1 else False
        nut_flush_draw_any_set_flop2 = True if self.nut_flush_draw_flop2 and self.flopped_any_set_flop2 else False
        return nut_flush_draw_any_set_flop1, nut_flush_draw_any_set_flop2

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

        if self.flopped_any_set_flop1:
            if not self.is_board_paired_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_straight_completed_on_flop1:
                flopped_any_set_flop1_nothing_completed = True
        if self.flopped_any_set_flop2:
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

    def flopped_house_with_overhouse_avail(self):
        """
        e.g. flop: 10 4 4 and I have a 10 and a 4 in my hand.
        """
        flopped_house_with_overhouse_avail_flop1 = True if self.high_or_low_paired_board_flop1 == 'low' and \
            all(card in self.num_list for card in (self.flop1_nums[0], self.flop1_nums[1])) else False
        flopped_house_with_overhouse_avail_flop2 = True if self.high_or_low_paired_board_flop2 == 'low' and \
            all(card in self.num_list for card in (self.flop2_nums[0], self.flop2_nums[1])) else False

        return flopped_house_with_overhouse_avail_flop1, flopped_house_with_overhouse_avail_flop2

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

    def trips_checker(self):
        """
        I’ll rate trips a 6 if I have 3 or more overlords. Otherwise I’ll rate it a 5.5

        Board paired high, means the first two cards must make up the paired cards! As flop is reverse sorted.

        Initially I didn't rate trips with overcards, but trips can be strongish if no resistance, so worth rating
        at least.
        """
        trips_in_my_hand_flop1 = False
        trips_in_my_hand_flop2 = False
        my_overcards_to_trips_on_flop1 = 0
        my_overcards_to_trips_on_flop2 = 0
        # Check if I have trips on a 'high' paired board
        if self.high_or_low_paired_board_flop1 == 'high':
            trips_in_my_hand_flop1 = True if self.flop1[0][0] in self.num_list else False
            for card in self.num_list:
                if card > self.flop1[0][0]:
                    my_overcards_to_trips_on_flop1 += 1
        if self.high_or_low_paired_board_flop2 == 'high':
            trips_in_my_hand_flop2 = True if self.flop2[0][0] in self.num_list else False
            for card in self.num_list:
                if card > self.flop2[0][0]:
                    my_overcards_to_trips_on_flop2 += 1
        # Check if I have trips on a 'low' paired board
        if self.high_or_low_paired_board_flop1 == 'low':
            trips_in_my_hand_flop1 = True if self.flop1[1][0] in self.num_list else False
        if self.high_or_low_paired_board_flop2 == 'low':
            trips_in_my_hand_flop2 = True if self.flop2[1][0] in self.num_list else False
        flopped_trips_with_three_or_more_overcards_flop1 = True if my_overcards_to_trips_on_flop1 >= 3 and trips_in_my_hand_flop1 and self.high_or_low_paired_board_flop1 == 'high' else False
        flopped_trips_with_less_than_three_overcards_flop1 = True if not flopped_trips_with_three_or_more_overcards_flop1 and trips_in_my_hand_flop1 and self.high_or_low_paired_board_flop1 == 'high' else False
        flopped_trips_with_three_or_more_overcards_flop2 = True if my_overcards_to_trips_on_flop2 >= 3 and trips_in_my_hand_flop2 and self.high_or_low_paired_board_flop2 == 'high' else False
        flopped_trips_with_less_than_three_overcards_flop2 = True if not flopped_trips_with_three_or_more_overcards_flop2 and trips_in_my_hand_flop2 and self.high_or_low_paired_board_flop2 == 'high' else False

        # flopped weak trips (i.e. trips with overcard on the board and I don't have that overcards, otherwise
        # I would have a full house)
        flopped_trips_flop1_with_overcard_on_board = True if not flopped_trips_with_three_or_more_overcards_flop1 and not flopped_trips_with_less_than_three_overcards_flop1 and trips_in_my_hand_flop1 else False
        flopped_trips_flop2_with_overcard_on_board = True if not flopped_trips_with_three_or_more_overcards_flop2 and not flopped_trips_with_less_than_three_overcards_flop2 and trips_in_my_hand_flop2 else False

        return flopped_trips_with_three_or_more_overcards_flop1, flopped_trips_with_three_or_more_overcards_flop2, flopped_trips_with_less_than_three_overcards_flop1, flopped_trips_with_less_than_three_overcards_flop2, flopped_trips_flop1_with_overcard_on_board, flopped_trips_flop2_with_overcard_on_board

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
        flopped_two_pair_with_top_pair_flop1 = True if self.any_two_pair_flop1 and self.flop1_nums[0] in self.num_list else False
        flopped_two_pair_with_top_pair_flop2 = True if self.any_two_pair_flop2 and self.flop2_nums[0] in self.num_list else False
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
            for card in self.num_list:
                if card == self.nut_flush_nums_flop1:
                    flop1_nut_flush_nums_index_tracker.append(self.num_list.index(card))
        for index in flop1_nut_flush_nums_index_tracker:
            if self.suit_list[index] == self.nut_flush_suit_flop1:
                flop1_nut_flush = True

        if self.is_flush_completed_on_flop2:
            for card in self.num_list:
                if card == self.nut_flush_nums_flop2:
                    flop2_nut_flush_nums_index_tracker.append(self.num_list.index(card))
        for index in flop2_nut_flush_nums_index_tracker:
            if self.suit_list[index] == self.nut_flush_suit_flop2:
                flop2_nut_flush = True

        return flop1_nut_flush, flop2_nut_flush

    def top_set_no_made_flush_straight_checker(self):
        """
        This function will return True if I have top set and there is no made flush or straight on the flop.
        """
        # check if we have top set
        top_set_no_made_flush_straight_flop1 = True if self.flopped_set_flop1 == 'top' else False
        top_set_no_made_flush_straight_flop2 = True if self.flopped_set_flop2 == 'top' else False

        # check if there are any made flush or straight completed on either flops
        if self.is_flush_completed_on_flop1 or self.is_straight_completed_on_flop1:
            top_set_no_made_flush_straight_flop1 = False
        if self.is_flush_completed_on_flop2 or self.is_straight_completed_on_flop2:
            top_set_no_made_flush_straight_flop2 = False

        return top_set_no_made_flush_straight_flop1, top_set_no_made_flush_straight_flop2

    def any_set_no_made_flush_straight_checker(self):
        # check if we have any set
        any_set_no_made_flush_straight_checker_flop1 = True if self.flopped_set_flop1 else False
        any_set_no_made_flush_straight_checker_flop2 = True if self.flopped_set_flop2 else False

        # check if there are any made flush or straight completed on either flops
        if self.is_flush_completed_on_flop1 or self.is_straight_completed_on_flop1:
            any_set_no_made_flush_straight_checker_flop1 = False
        if self.is_flush_completed_on_flop2 or self.is_straight_completed_on_flop2:
            any_set_no_made_flush_straight_checker_flop2 = False

        return any_set_no_made_flush_straight_checker_flop1, any_set_no_made_flush_straight_checker_flop2

    def nut_flush_draw_any_wrap(self):
        flopped_nut_flush_draw_any_wrap_flop1 = False
        flopped_nut_flush_draw_any_wrap_flop2 = False

        # check if there is a wrap and I have nut wrap
        if self.three_card_wrap_combis_on_flop1:
            for three_card_combi in range(len(self.three_card_wrap_combis_on_flop1)):  # checking for any wrap
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[three_card_combi]):
                    flopped_nut_flush_draw_any_wrap_flop1 = True
                    break
        if self.three_card_wrap_combis_on_flop2:
            for three_card_combi in range(len(self.three_card_wrap_combis_on_flop2)):  # checking for any wrap
                if all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[three_card_combi]):
                    flopped_nut_flush_draw_any_wrap_flop2 = True
                    break

        # check if I have nut flush draw
        if not self.flopped_nut_flush_draw_flop1:
            flopped_nut_flush_draw_any_wrap_flop1 = False
        if not self.flopped_nut_flush_draw_flop2:
            flopped_nut_flush_draw_any_wrap_flop2 = False

        return flopped_nut_flush_draw_any_wrap_flop1, flopped_nut_flush_draw_any_wrap_flop2

    def flopped_nut_straight_with_house_or_flush_redraw(self):
        flopped_nut_straight_with_house_flush_redraw_flop1 = False
        flopped_nut_straight_with_house_flush_redraw_flop2 = False

        # check if I flopped any flush draw
        flopped_any_flush_draw_flop1 = True if self.is_flush_draw_on_flop1 and self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2 else False
        flopped_any_flush_draw_flop2 = True if self.is_flush_draw_on_flop2 and self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2 else False

        if self.two_card_combis_that_complete_the_straight_on_flop1:
            # check I have nut straight
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                # check if I have set or flush redraw
                if self.flopped_set_flop1 or flopped_any_flush_draw_flop1:
                    flopped_nut_straight_with_house_flush_redraw_flop1 = True

        if self.two_card_combis_that_complete_the_straight_on_flop2:
            if all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                if self.flopped_set_flop2 or flopped_any_flush_draw_flop2:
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

    def any_set_on_made_flush_straight_board(self):
        """
        This function will return whether I have any set on a made flush or made straight flop.
        """
        top_set_on_made_flush_straight_flop1 = False
        top_set_on_made_flush_straight_flop2 = False

        if self.flopped_set_flop1:
            if self.is_straight_completed_on_flop1 or self.is_flush_completed_on_flop1:
                top_set_on_made_flush_straight_flop1 = True
        if self.flopped_set_flop2:
            if self.is_straight_completed_on_flop2 or self.is_flush_completed_on_flop2:
                top_set_on_made_flush_straight_flop2 = True

        return top_set_on_made_flush_straight_flop1, top_set_on_made_flush_straight_flop2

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

        return flopped_nut_AKQJ10_straight_rainbow_board_flop1, flopped_nut_AKQJ10_straight_rainbow_board_flop2, flopped_nut_AKQJ10_straight_non_rainbow_board_flop1, flopped_nut_AKQJ10_straight_non_rainbow_board_flop2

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
        flop1_nums = {card[0] for card in self.flop1}
        flop2_nums = {card[0] for card in self.flop2}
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
        AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw = False
        AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw = False

        if AKQJ10_wrap_on_flop1_in_my_hand and self.is_flush_draw_on_flop1:
            index_of_flush_suit = [self.suit_list.index(card_suit) for card_suit in self.suit_list if card_suit == self.nut_flush_draw_suit_on_flop1]
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2:
                if index_of_flush_suit:
                    if self.num_list[index_of_flush_suit[0]] >= 12:
                        AKQJ10_wrap_with_flush_redraw_flop1 = True
                    else:
                        AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw = True
            else:
                AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw = True

        if AKQJ10_wrap_on_flop2_in_my_hand and self.is_flush_draw_on_flop2:
            index_of_flush_suit = [self.suit_list.index(card_suit) for card_suit in self.suit_list if card_suit == self.nut_flush_draw_suit_on_flop2]
            if self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2:
                if index_of_flush_suit:
                    if self.num_list[index_of_flush_suit[0]] >= 12:
                        AKQJ10_wrap_with_flush_redraw_flop2 = True
                    else:
                        AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw = True
            else:
                AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw = True

        # if flush or paired board, rate this hand/function as 0, because the wrap is worthless
        if self.is_flush_completed_on_flop1 or self.is_board_paired_on_flop1:
            AKQJ10_wrap_on_rainbow_flop1_board = False
            AKQJ10_wrap_with_flush_redraw_flop1 = False
            AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw = False
        if self.is_flush_completed_on_flop2 or self.is_board_paired_on_flop2:
            AKQJ10_wrap_on_rainbow_flop2_board = False
            AKQJ10_wrap_with_flush_redraw_flop2 = False
            AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw = False

        return AKQJ10_wrap_on_rainbow_flop1_board, AKQJ10_wrap_on_rainbow_flop2_board, AKQJ10_wrap_with_flush_redraw_flop1, AKQJ10_wrap_with_flush_redraw_flop2, AKQJ10_wrap_on_flop1_in_my_hand_with_low_no_flush_draw, AKQJ10_wrap_on_flop2_in_my_hand_with_low_no_flush_draw

    def AKQJ10_wrap_top_two_pair(self):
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

    def AKQJ10_wrap_nut_flush_draw(self):
        AKQJ10_wrap_nut_flush_draw_flop1 = True if self.AKQJ10_wrap_with_flush_redraw_flop1 and self.flopped_nut_flush_draw_flop1 else False
        AKQJ10_wrap_nut_flush_draw_flop2 = True if self.AKQJ10_wrap_with_flush_redraw_flop2 and self.flopped_nut_flush_draw_flop2 else False
        return AKQJ10_wrap_nut_flush_draw_flop1, AKQJ10_wrap_nut_flush_draw_flop2

    def nut_wrap_non_nut_flush_draw(self):
        # check if there is a wrap and I have nut wrap
        flopped_nut_wrap_flop1 = True if self.three_card_wrap_combis_on_flop1 and \
            all(card in self.num_list for card in self.three_card_wrap_combis_on_flop1[0]) else False
        flopped_nut_wrap_flop2 = True if self.three_card_wrap_combis_on_flop2 and \
            all(card in self.num_list for card in self.three_card_wrap_combis_on_flop2[0]) else False

        # check if I flopped any flush draw
        flopped_nut_wrap_non_nut_flush_draw_flop1 = True if self.is_flush_draw_on_flop1 and \
            flopped_nut_wrap_flop1 and self.suit_list.count(self.nut_flush_draw_suit_on_flop1) >= 2 else False
        flopped_nut_wrap_non_nut_flush_draw_flop2 = True if self.is_flush_draw_on_flop2 and \
            flopped_nut_wrap_flop2 and self.suit_list.count(self.nut_flush_draw_suit_on_flop2) >= 2 else False

        # Nullification - if board paired or flush completed; straight completed I think is okay as I could have higher wrap but not the straight
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1:
            flopped_nut_wrap_non_nut_flush_draw_flop1 = False
            flopped_nut_wrap_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2:
            flopped_nut_wrap_non_nut_flush_draw_flop2 = False
            flopped_nut_wrap_flop2 = False

        return flopped_nut_wrap_non_nut_flush_draw_flop1, flopped_nut_wrap_non_nut_flush_draw_flop2, flopped_nut_wrap_flop1, flopped_nut_wrap_flop2

    def non_nut_wrap_nut_flush_draw(self):
        # check if there is a wrap possible on flop and if I have any wrap
        flopped_any_wrap_flop1 = True if self.three_card_wrap_combis_on_flop1 and \
            any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1) else False
        flopped_any_wrap_flop2 = True if self.three_card_wrap_combis_on_flop2 and \
            any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2) else False

        # check if I flopped nut flush draw
        flopped_non_nut_wrap_nut_flush_draw_flop1 = True if self.flopped_nut_flush_draw_flop1 and flopped_any_wrap_flop1 else False
        flopped_non_nut_wrap_nut_flush_draw_flop2 = True if self.flopped_nut_flush_draw_flop2 and flopped_any_wrap_flop2 else False
        return flopped_non_nut_wrap_nut_flush_draw_flop1, flopped_non_nut_wrap_nut_flush_draw_flop2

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

    def middle_set_with_nut_wrap(self):
        """Checks and returns True if we have middle set with nut wrap on rainbow and non_rainbow board"""
        middle_set_nut_wrap_rainbow_flop1 = True if self.flopped_set_flop1 == 'middle' and self.flopped_nut_wrap_on_rainbow_board_flop1 else False
        middle_set_nut_wrap_rainbow_flop2 = True if self.flopped_set_flop2 == 'middle' and self.flopped_nut_wrap_on_rainbow_board_flop2 else False
        middle_set_nut_wrap_non_rainbow_flop1 = True if self.flopped_set_flop1 == 'middle' and self.flopped_nut_wrap_on_non_rainbow_board_flop1 else False
        middle_set_nut_wrap_non_rainbow_flop2 = True if self.flopped_set_flop2 == 'middle' and self.flopped_nut_wrap_on_non_rainbow_board_flop2 else False
        return middle_set_nut_wrap_rainbow_flop1, middle_set_nut_wrap_rainbow_flop2, middle_set_nut_wrap_non_rainbow_flop1, middle_set_nut_wrap_non_rainbow_flop2

    def any_wrap_on_rainbow_board(self):
        """rainbow board is one where there is no flush draw available and no completed flush"""
        # check if there is a wrap possible on flop and if I have any wrap
        flopped_any_wrap_flop1 = True if self.three_card_wrap_combis_on_flop1 and \
            any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1) else False
        flopped_any_wrap_flop2 = True if self.three_card_wrap_combis_on_flop2 and \
            any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2) else False

        # check no flush draw and no flush completed on either flops
        flopped_any_wrap_on_rainbow_board_flop1 = True if flopped_any_wrap_flop1 and not self.is_flush_draw_on_flop1 \
            and not self.is_flush_completed_on_flop1 and not self.AKQJ10_wrap_on_rainbow_flop1_board else False
        flopped_any_wrap_on_rainbow_board_flop2 = True if flopped_any_wrap_flop2 and not self.is_flush_draw_on_flop2 \
            and not self.is_flush_completed_on_flop2 and not self.AKQJ10_wrap_on_rainbow_flop2_board else False

        return flopped_any_wrap_on_rainbow_board_flop1, flopped_any_wrap_on_rainbow_board_flop2

    def second_nut_flush_draw_with_two_pair_or_overpair_on_flop(self):
        """
        Returns True if we have the second nut flush draw, with an overpair or two pair on the board

        TO DO (maybe): should this not return True if I have the nut flush draw also?
        """
        flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop1 = False
        flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop2 = False

        # Check if second nut flush draw exists and is in my hand
        if self.second_nut_flush_draw_nums_flop1:
            for num, suit in zip(self.num_list, self.suit_list):
                if num == self.second_nut_flush_draw_nums_flop1 and suit == self.second_nut_flush_draw_suit_flop1:
                    if self.suit_list.count(self.second_nut_flush_draw_suit_flop1) >= 2:
                        flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop1 = True
        # Check if I have overpair or two pair
        if not self.any_two_pair_flop1 and not self.overpair_on_flop1:
            flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop1 = False

        # same as above but flop2
        if self.second_nut_flush_draw_nums_flop2:
            for num, suit in zip(self.num_list, self.suit_list):
                if num == self.second_nut_flush_draw_nums_flop2 and suit == self.second_nut_flush_draw_suit_flop2:
                    if self.suit_list.count(self.second_nut_flush_draw_suit_flop2) >= 2:
                        flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop2 = True
        # Check if I have overpair or two pair
        if not self.any_two_pair_flop2 and not self.overpair_on_flop2:
            flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop2 = False

        return flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop1, flopped_second_nut_flush_draw_with_two_pair_or_overpair_flop2

    def open_ended_straight_draw_with_overpair_on_rainbow_flop(self):
        """
        Returns True if I have an open ended straight draw on a rainbow board with an overpair to the board.
        I MUST have the nut straight draw for this to be True.
        """
        nut_straight_draw_on_rainbow_board_with_overpair_on_flop1 = False
        nut_straight_draw_on_rainbow_board_with_overpair_on_flop2 = False

        if self.two_card_straight_draw_combi_flop1:
            # check I have the nut straight draw
            if all(card in self.num_list for card in self.two_card_straight_draw_combi_flop1[0]):
                if self.overpair_on_flop1:
                    nut_straight_draw_on_rainbow_board_with_overpair_on_flop1 = True

        if self.two_card_straight_draw_combi_flop2:
            # check I have the nut straight draw
            if all(card in self.num_list for card in self.two_card_straight_draw_combi_flop2[0]):
                if self.overpair_on_flop2:
                    nut_straight_draw_on_rainbow_board_with_overpair_on_flop2 = True

        if not self.is_flop1_rainbow:
            nut_straight_draw_on_rainbow_board_with_overpair_on_flop1 = False
        if not self.is_flop2_rainbow:
            nut_straight_draw_on_rainbow_board_with_overpair_on_flop2 = False

        return nut_straight_draw_on_rainbow_board_with_overpair_on_flop1, nut_straight_draw_on_rainbow_board_with_overpair_on_flop2

    def nut_straight_on_closed_non_rainbow_board(self):
        flopped_nut_straight_on_closed_non_rainbow_flop1 = False
        flopped_nut_straight_on_closed_non_rainbow_flop2 = False
        if self.is_straight_completed_on_flop1:
            if not self.is_flop1_rainbow and self.open_or_closed_straight_flop1 == 'C' and all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop1[0]):
                flopped_nut_straight_on_closed_non_rainbow_flop1 = True
        if self.is_straight_completed_on_flop2:
            if not self.is_flop2_rainbow and self.open_or_closed_straight_flop2 == 'C' and all(card in self.num_list for card in self.two_card_combis_that_complete_the_straight_on_flop2[0]):
                flopped_nut_straight_on_closed_non_rainbow_flop2 = True

        return flopped_nut_straight_on_closed_non_rainbow_flop1, flopped_nut_straight_on_closed_non_rainbow_flop2

    def any_set_on_a_non_completed_flop(self):
        any_set_nothing_completed_flop1 = True if self.flopped_set_flop1 and not self.is_straight_completed_on_flop1 and not self.is_flush_completed_on_flop1 and not self.is_board_paired_on_flop1 else False
        any_set_nothing_completed_flop2 = True if self.flopped_set_flop2 and not self.is_straight_completed_on_flop2 and not self.is_flush_completed_on_flop2 and not self.is_board_paired_on_flop2 else False
        return any_set_nothing_completed_flop1, any_set_nothing_completed_flop2

    def nut_straight_on_any_board_flop(self):
        flopped_nut_straight_flop1 = False
        flopped_nut_straight_flop2 = False
        if self.is_straight_completed_on_flop1:
            nut_straight_nums_flop1 = self.two_card_combis_that_complete_the_straight_on_flop1[0]
            flopped_nut_straight_flop1 = True if all(num in self.num_list for num in nut_straight_nums_flop1) else False
        if self.is_straight_completed_on_flop2:
            nut_straight_nums_flop2 = self.two_card_combis_that_complete_the_straight_on_flop2[0]
            flopped_nut_straight_flop2 = True if all(num in self.num_list for num in nut_straight_nums_flop2) else False

        # Nullification done in is_straight_completed_on_flop1
        return flopped_nut_straight_flop1, flopped_nut_straight_flop2
    
    def high_two_pair_on_flop_rainbow_board(self):
        """
        Returns True if I have two pair that is 11 or above, and the flop is rainbow.
        """
        top_two_pair_jacks_plus_rainbow_flop1 = False
        top_two_pair_jacks_plus_rainbow_flop2 = False
        if self.flopped_top_two_pair_on_flop1 and all(card in [11, 12, 13, 14] for card in self.top_two_pair_cards_flop1):
            if self.is_flop1_rainbow:
                top_two_pair_jacks_plus_rainbow_flop1 = True
        if self.flopped_top_two_pair_on_flop2 and all(card in [11, 12, 13, 14] for card in self.top_two_pair_cards_flop2):
            if self.is_flop2_rainbow:
                top_two_pair_jacks_plus_rainbow_flop2 = True

        # nullification
        if self.is_board_paired_on_flop1:
            top_two_pair_jacks_plus_rainbow_flop1 = False
        if self.is_board_paired_on_flop2:
            top_two_pair_jacks_plus_rainbow_flop2 = False

        return top_two_pair_jacks_plus_rainbow_flop1, top_two_pair_jacks_plus_rainbow_flop2

    def top_two_pair_ace_or_king_with_at_least_8(self):
        """Returns True if I have top two pair, where top card is a ace or king.
        And the other card is at least an 8 or higher."""
        top_two_pair_ace_or_king_with_at_least_8_flop1 = False
        top_two_pair_ace_or_king_with_at_least_8_flop2 = False

        if self.flop1_nums[0] in (14,13) and self.flop1_nums[1] >= 8:
            if self.flop1_nums[0] in self.num_list and self.flop1_nums[1] in self.num_list:
                top_two_pair_ace_or_king_with_at_least_8_flop1 = True
        if self.flop2_nums[0] in (14,13) and self.flop2_nums[1] >= 8:
            if self.flop2_nums[0] in self.num_list and self.flop2_nums[1] in self.num_list:
                top_two_pair_ace_or_king_with_at_least_8_flop2 = True

        # Nullification
        if self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1 or self.is_straight_completed_on_flop1:
            top_two_pair_ace_or_king_with_at_least_8_flop1 = False
        if self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2 or self.is_straight_completed_on_flop2:
            top_two_pair_ace_or_king_with_at_least_8_flop2 = False

        return top_two_pair_ace_or_king_with_at_least_8_flop1, top_two_pair_ace_or_king_with_at_least_8_flop2

    def any_straight_or_wrap_draw(self):
        """Returns True if I have ANY straight or wrap draw on the flop"""
        straight_or_wrap_draw_on_flop1 = False
        straight_or_wrap_draw_on_flop2 = False
        # check if there is a wrap possible on flop and if I have any wrap
        if self.three_card_wrap_combis_on_flop1 and any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop1):
            straight_or_wrap_draw_on_flop1 = True
        if self.three_card_wrap_combis_on_flop2 and any(all(card in self.num_list for card in wrap) for wrap in self.three_card_wrap_combis_on_flop2):
            straight_or_wrap_draw_on_flop2 = True
        # check if there is a straight draw possible and if I have it
        if self.two_card_straight_draw_combi_flop1 and any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop1):
            straight_or_wrap_draw_on_flop1 = True
        if self.two_card_straight_draw_combi_flop2 and any(all(card in self.num_list for card in str_drw_combi) for str_drw_combi in self.two_card_straight_draw_combi_flop2):
            straight_or_wrap_draw_on_flop2 = True

        # nullify if any of these completed: flush, board pair or straight
        if self.is_straight_completed_on_flop1 or self.is_board_paired_on_flop1 or self.is_flush_completed_on_flop1 or \
                self.any_wrap_on_rainbow_board_flop1 or self.AKQJ10_wrap_on_rainbow_flop1_board or self.flopped_nut_wrap_on_rainbow_board_flop1:
            straight_or_wrap_draw_on_flop1 = False
        if self.is_straight_completed_on_flop2 or self.is_board_paired_on_flop2 or self.is_flush_completed_on_flop2 or \
                self.any_wrap_on_rainbow_board_flop2 or self.AKQJ10_wrap_on_rainbow_flop2_board or self.flopped_nut_wrap_on_rainbow_board_flop2:
            straight_or_wrap_draw_on_flop2 = False
        return straight_or_wrap_draw_on_flop1, straight_or_wrap_draw_on_flop2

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
        elif self.any_flush_draw_flop1:
            how_nutted_is_my_flush_draw_flop1 = 'baby'
        if [self.nut_flush_draw_nums_on_flop2, self.nut_flush_draw_suit_on_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'first'
        elif [self.second_nut_flush_draw_nums_flop2, self.second_nut_flush_draw_suit_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'second'
        elif [self.third_nut_flush_draw_nums_flop2, self.third_nut_flush_draw_suit_flop2] in num_suit_list:
            how_nutted_is_my_flush_draw_flop2 = 'third'
        elif self.any_flush_draw_flop2:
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
        return flopped_nut_straight_flop1, flopped_nut_straight_flop2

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

    def any_made_flush(self):
        """ Returns True if I have any made flush, no matter how small"""
        flopped_flush_flop1 = False
        flopped_flush_flop2 = False
        if self.is_flush_completed_on_flop1:
            if self.suit_list.count(self.nut_flush_suit_flop1) >= 2:
                flopped_flush_flop1 = True
        if self.is_flush_completed_on_flop2:
            if self.suit_list.count(self.nut_flush_suit_flop2) >= 2:
                flopped_flush_flop2 = True

        # Nullify if board paired
        if self.is_board_paired_on_flop1:
            flopped_flush_flop1 = False
        if self.is_board_paired_on_flop2:
            flopped_flush_flop2 = False

        return flopped_flush_flop1, flopped_flush_flop2

    def any_two_pair(self):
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

    def any_non_nut_straight(self):
        """Returns True if I flopped any non-nut straight"""
        flopped_any_non_nut_straight_flop1 = False
        flopped_any_non_nut_straight_flop2 = False
        if len(self.two_card_combis_that_complete_the_straight_on_flop1) > 1:
            for two_card_combi in self.two_card_combis_that_complete_the_straight_on_flop1:
                if all(card in self.num_list for card in two_card_combi):
                    flopped_any_non_nut_straight_flop1 = True
                    break
        if len(self.two_card_combis_that_complete_the_straight_on_flop2) > 1:
            for two_card_combi in self.two_card_combis_that_complete_the_straight_on_flop2:
                if all(card in self.num_list for card in two_card_combi):
                    flopped_any_non_nut_straight_flop2 = True
                    break
        return flopped_any_non_nut_straight_flop1, flopped_any_non_nut_straight_flop2


# x = AnalyseMyHandOnFlop()
# AnalyseMyHandOnFlop.organise_flop('whatever')

# x = FlopHelper()
