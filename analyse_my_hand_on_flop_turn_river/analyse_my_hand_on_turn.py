from collections import Counter
import logging
import itertools
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


class AnalyseTurnDecision:

    def __init__(self, guy_to_right_bet_size,pot_size,
                 my_position, num_list, suit_list, big_blind):

        self.guy_to_right_bet_size = guy_to_right_bet_size
        self.pot_size = pot_size
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list
        self.big_blind = big_blind

    def first_bettor_on_turn(self, hand_rating_on_turn1, hand_rating_on_turn2):
        """
        This function will cover the case where it is checked to me on the flop and I have something decent on one
        board and not much/nothing on the other board.
        Basically not enough for hand_rating to say 'BET'.

        #1) if all checked on flop and checked to me on turn and I hit any sort of house -> BET
        (I generalised this to any 6.5 rated hand, rather than just house but house was the intention)
        this will be better when I split DRAW and MADE strat on the turn, but for now any 6.5 rated, bet it if it was passive before me.
        """
        return hand_rating_on_turn1 >= 6.5 or hand_rating_on_turn2 >= 6.5

    def both_turn_combination_rating_check(self, hand_rating_on_turn1, hand_rating_on_turn2, AMHOT, turn1, turn2,
                                           extra_information):
        """
        #1.
        If I have AKQJ10 straight on turn (no board pair or flush completed), and two pair on other board
        where one of the cards is A or K OR top two pair with nothing completed in both cases, then BET and get it in.

        #2. If I have top set with nothing completed on one board and nothing is completed on other board.
        OR I was aggressor on flop OR I have something weak on other baord that could turn into something on the river.

        #3.
        If I have a set on one board with nothing completed and it is ONE-TONED straight or flush.
        And I also have a set on other board with straight completed.

        #4. TO BE ADDED: If I have big draws on both boards - see SPR in this vid, I think it is perfect to set up for jam on the river.
        Sometimes, if opp bet on turn, and nuts change on river and I missed, I still pot it, it is enough to get them to fold
        if it is a full pot bet.
        NEED TO SPLIT TURN INTO MADE AND DRAW!!! to code this
        """
        nothing_completed_turn1 = True if (not AMHOT.did_board_pair_on_turn1 and not AMHOT.did_straight_complete_on_turn1 and not AMHOT.did_flush_completed_on_turn1) else False
        nothing_completed_turn2 = True if (not AMHOT.did_board_pair_on_turn2 and not AMHOT.did_straight_complete_on_turn2 and not AMHOT.did_flush_completed_on_turn2) else False
        turn1_weak_made_stuff_or_draw = True if any([AMHOT.is_flush_draw_in_my_hand_turn1, AMHOT.is_top_two_pair_in_my_hand_turn1,
                                                     AMHOT.any_two_pair_in_my_hand_turn1, AMHOT.any_wrap_in_my_hand_turn1]) else False
        turn2_weak_made_stuff_or_draw = True if any([AMHOT.is_flush_draw_in_my_hand_turn2, AMHOT.is_top_two_pair_in_my_hand_turn2,
                                                     AMHOT.any_two_pair_in_my_hand_turn2, AMHOT.any_wrap_in_my_hand_turn2]) else False

        # 1.
        if AMHOT.AKQJ10_nut_straight_in_my_hand_turn1:
            if nothing_completed_turn2:
                if AMHOT.is_top_two_pair_in_my_hand_turn2 or (AMHOT.any_two_pair_in_my_hand_turn2 and AMHOT.any_two_pair_with_A_K_top_pair_turn2):
                    return True
        if AMHOT.AKQJ10_nut_straight_in_my_hand_turn2:
            if nothing_completed_turn1:
                if AMHOT.is_top_two_pair_in_my_hand_turn1 or (AMHOT.any_two_pair_in_my_hand_turn1 and AMHOT.any_two_pair_with_A_K_top_pair_turn1):
                    return True

        # 2.
        if nothing_completed_turn1 and AMHOT.is_top_set_in_my_hand_turn1:
            if turn2_weak_made_stuff_or_draw:
                return True
            if extra_information['i_bet_on_flop']:
                return True
            if nothing_completed_turn2:
                return True
        if nothing_completed_turn2 and AMHOT.is_top_set_in_my_hand_turn2:
            if turn1_weak_made_stuff_or_draw:
                return True
            if extra_information['i_bet_on_flop']:
                return True
            if nothing_completed_turn1:
                return True

        # 3.
        flop1_one_toned = True if (AMHOT.is_flush_draw_on_turn1 and not AMHOT.two_card_combi_completing_straight_on_turn1) \
        or (not AMHOT.is_flush_draw_on_turn1 and AMHOT.two_card_combi_completing_straight_on_turn1) else False
        flop2_one_toned = True if (AMHOT.is_flush_draw_on_turn2 and not AMHOT.two_card_combi_completing_straight_on_turn2) \
            or (not AMHOT.is_flush_draw_on_turn2 and AMHOT.two_card_combi_completing_straight_on_turn2) else False
        if AMHOT.hand_ratings_turn1['set_with_nothing_completed'] and flop1_one_toned:
            if AMHOT.hand_ratings_turn2['set_with_something_completed']:
                print('exploit 3 met, heads up in position, three high cards on both turns and it was checked on flop')
                logger.info('exploit 2 met, heads up in position, three high cards on both turns and it was checked on flop')
                return True
        if AMHOT.hand_ratings_turn2['set_with_nothing_completed'] and flop2_one_toned:
            if AMHOT.hand_ratings_turn1['set_with_something_completed']:
                return True

        return False

    def analyse_action_on_turn(self, hand_rating_on_turn1, hand_rating_on_turn2, extra_information, AMHOT, turn1, turn2):

        first_bettor = self.first_bettor_on_turn(hand_rating_on_turn1, hand_rating_on_turn2)

        both_turn_ratings = self.both_turn_combination_rating_check(hand_rating_on_turn1, hand_rating_on_turn2, AMHOT,
                                                                    turn1, turn2, extra_information)
        # STRATEGY FOR MY PLAY:
        # For now I'll ignore SPR for check raising. When I record my plays; much easier to identify where I can go for check raises;
        if hand_rating_on_turn1 == 7 or hand_rating_on_turn2 == 7:
            return 'BET', first_bettor
        if (hand_rating_on_turn1 == 6.75 and hand_rating_on_turn2 >= 5) or (hand_rating_on_turn2 == 6.75 and hand_rating_on_turn1 >= 5):
            return 'BET', first_bettor
        if (hand_rating_on_turn1 == 6.5 and hand_rating_on_turn2 == 6) or (hand_rating_on_turn2 == 6.5 and hand_rating_on_turn1 == 6):
            return 'BET', first_bettor
        if (hand_rating_on_turn1 == 6 and hand_rating_on_turn2 >= 5) or (hand_rating_on_turn2 == 6 and hand_rating_on_turn1 >= 5):
            if not self.guy_to_right_bet_size:
                return 'BET', first_bettor

        if both_turn_ratings:
            return 'BET', first_bettor

        # NEED TO ATT IF IT IS THREE-BET SOMEWHERE HERE.
        # ALSO NEED TO SEE HOW DEEP OR NOT DEEP WE ARE - I.E. SPR
        # TO DO: LOOK AT NEW RATINGS AND SEE IF THIS PLAY MAKES SENSE HERE.
        if hand_rating_on_turn1 == 6.75 or hand_rating_on_turn2 == 6.75:
            # add here if three-bet and we are deep then potentially fold.
            if self.guy_to_right_bet_size:
                return 'CALL', first_bettor

        if not self.guy_to_right_bet_size:
            return 'CALL', first_bettor
        else:
            return 'FOLD', first_bettor


class AnalyseMyHandOnTurn:

    def __init__(self, num_list, suit_list, turn1, turn2):

        self.num_list = num_list
        self.suit_list = suit_list

        self.turn1 = turn1
        self.turn2 = turn2

        # Check what is available to hit on the turn
        # Did board pair
        self.did_board_pair_on_turn_generator = AnalyseMyHandOnTurn.did_board_pair_on_turn(self.turn1)
        self.did_board_pair_on_turn1 = self.did_board_pair_on_turn_generator[0]
        self.board_pair_top_card_turn1 = self.did_board_pair_on_turn_generator[1]
        self.did_board_pair_on_turn_generator = AnalyseMyHandOnTurn.did_board_pair_on_turn(self.turn2)
        self.did_board_pair_on_turn2 = self.did_board_pair_on_turn_generator[0]
        self.board_pair_top_card_turn2 = self.did_board_pair_on_turn_generator[1]
        print('###########BELOW I AM PRINTING WHAT IS AVAILABLE ON THE FLOP:###############')
        if self.did_board_pair_on_turn1:
            print(f'turn1 is paired, is it top card paired: {self.board_pair_top_card_turn1}')
        if self.did_board_pair_on_turn2:
            print(f'turn2 is paired, is it top card paired: {self.board_pair_top_card_turn2}')

        # Did flush complete
        self.flush_complete_on_turn = self.flush_completed_on_turn()
        self.did_flush_completed_on_turn1 = self.flush_complete_on_turn[0]
        self.nut_flush_nums_turn1 = self.flush_complete_on_turn[1]
        self.nut_flush_suit_turn1 = self.flush_complete_on_turn[2]
        self.did_flush_completed_on_turn2 = self.flush_complete_on_turn[3]
        self.nut_flush_nums_turn2 = self.flush_complete_on_turn[4]
        self.nut_flush_suit_turn2 = self.flush_complete_on_turn[5]
        if self.did_flush_completed_on_turn1:
            print(f'turn1 flush completed, nut flush nums and suit is: {self.nut_flush_nums_turn1} {self.nut_flush_suit_turn1}')
        if self.did_flush_completed_on_turn2:
            print(f'turn2 flush completed, nut flush nums and suit is: {self.nut_flush_nums_turn2} {self.nut_flush_suit_turn2}')
        # Did straight complete
        self.any_straight_completed_on_turn_generator = AnalyseMyHandOnTurn.any_straight_completed_on_turn(self.turn1)
        self.did_straight_complete_on_turn1 = self.any_straight_completed_on_turn_generator[0]
        self.two_card_combi_completing_straight_on_turn1 = self.any_straight_completed_on_turn_generator[1]
        self.any_straight_completed_on_turn_generator = AnalyseMyHandOnTurn.any_straight_completed_on_turn(self.turn2)
        self.did_straight_complete_on_turn2 = self.any_straight_completed_on_turn_generator[0]
        self.two_card_combi_completing_straight_on_turn2 = self.any_straight_completed_on_turn_generator[1]
        self.two_cards_completing_AKQJ10_straight_turn_generator = self.two_cards_completing_AKQJ10_straight_turn()
        self.two_cards_completing_AKQJ10_straight_turn1 = self.two_cards_completing_AKQJ10_straight_turn_generator[0]
        self.two_cards_completing_AKQJ10_straight_turn2 = self.two_cards_completing_AKQJ10_straight_turn_generator[1]
        if self.did_straight_complete_on_turn1:
            print(f'turn1 straight completed, all two cards straight completing combis are: {self.two_card_combi_completing_straight_on_turn1}')
        if self.did_straight_complete_on_turn2:
            print(f'turn2 straight completed, all two cards straight completing combis are: {self.two_card_combi_completing_straight_on_turn2}')

        # Any flush draws on turn
        self.flush_draw_on_turn_generator = self.any_flush_draw_on_turn()
        self.is_flush_draw_on_turn1 = self.flush_draw_on_turn_generator[0]
        self.list_of_nut_flush_draw_num_suit_on_turn1 = self.flush_draw_on_turn_generator[1]
        self.is_flush_draw_on_turn2 = self.flush_draw_on_turn_generator[2]
        self.list_of_nut_flush_draw_num_suit_on_turn2 = self.flush_draw_on_turn_generator[3]
        if self.is_flush_draw_on_turn1:
            print(f'turn1 there is a flush draw, list of nut flush draw nums and suit are: {self.list_of_nut_flush_draw_num_suit_on_turn1}')
        if self.is_flush_draw_on_turn2:
            print(f'turn2 there is a flush draw, list of nut flush draw nums and suit are: {self.list_of_nut_flush_draw_num_suit_on_turn2}')
        # Any wrap draws on turn
        self.wrap_draw_on_turn_generator = AnalyseMyHandOnTurn.any_wrap_draw_on_turn(self.turn1)
        self.is_wrap_draw_on_turn1 = self.wrap_draw_on_turn_generator[0]
        self.list_of_all_three_card_wrap_combi_turn1 = self.wrap_draw_on_turn_generator[1]
        self.wrap_draw_on_turn_generator = AnalyseMyHandOnTurn.any_wrap_draw_on_turn(self.turn2)
        self.is_wrap_draw_on_turn2 = self.wrap_draw_on_turn_generator[0]
        self.list_of_all_three_card_wrap_combi_turn2 = self.wrap_draw_on_turn_generator[1]
        if self.is_wrap_draw_on_turn1:
            print(f'turn1 there is a wrap draw, list of three card wrap combi on turn1: {self.list_of_all_three_card_wrap_combi_turn1}')
        if self.is_wrap_draw_on_turn2:
            print(f'turn2 there is a wrap draw, list of three card wrap combi on turn1: {self.list_of_all_three_card_wrap_combi_turn2}')

        # Is straight flush possible on turn, or rather all two card straight flush combis
        # e.g. [[[8, 'C'], [7, 'C']], [[6, 'D'], [5, 'D']]]
        self.two_card_straight_flush_on_turn_combis = self.two_card_straight_flush_combis_on_turn_generator()

        # CHECK WHAT I HAVE IN MY HAND FROM THE ABOVE!::::

        # Check if any flushes in my hand
        self.is_flush_draw_in_my_hand_turn_generator = self.is_flush_draw_in_my_hand()
        self.is_flush_draw_in_my_hand_turn1 = self.is_flush_draw_in_my_hand_turn_generator[0]
        self.is_flush_draw_in_my_hand_turn2 = self.is_flush_draw_in_my_hand_turn_generator[1]
        self.is_nut_flush_draw_in_my_hand_turn1 = self.is_flush_draw_in_my_hand_turn_generator[2]
        self.is_nut_flush_draw_in_my_hand_turn2 = self.is_flush_draw_in_my_hand_turn_generator[3]

        # Check if any sets in my hand
        self.is_any_set_my_hand_turn_generator = self.is_any_set_my_hand_turn()
        self.is_top_set_in_my_hand_turn1 = self.is_any_set_my_hand_turn_generator[0]
        self.is_top_set_in_my_hand_turn2 = self.is_any_set_my_hand_turn_generator[1]
        self.is_any_set_in_my_hand_turn1 = self.is_any_set_my_hand_turn_generator[2]
        self.is_any_set_in_my_hand_turn2 = self.is_any_set_my_hand_turn_generator[3]

        # Check if top two pair in my hand
        self.top_two_pair_generator = self.top_two_pair()
        self.is_top_two_pair_in_my_hand_turn1 = self.top_two_pair_generator[0]
        self.is_top_two_pair_in_my_hand_turn2 = self.top_two_pair_generator[1]

        # Check if I have two pair on the turn
        self.any_two_pair_on_turn_generator = self.any_two_pair_on_turn()
        self.any_two_pair_in_my_hand_turn1 = self.any_two_pair_on_turn_generator[0]
        self.any_two_pair_in_my_hand_turn2 = self.any_two_pair_on_turn_generator[1]
        self.any_two_pair_with_A_K_top_pair_turn1 = self.any_two_pair_on_turn_generator[2]
        self.any_two_pair_with_A_K_top_pair_turn2 = self.any_two_pair_on_turn_generator[3]

        # Check if I have the nut AKQJ10 straight
        self.AKQJ10_nut_straight_in_my_hand_turn_generator = self.AKQJ10_nut_straight_in_my_hand_turn()
        self.AKQJ10_nut_straight_in_my_hand_turn1 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[0]
        self.AKQJ10_nut_straight_in_my_hand_turn2 = self.AKQJ10_nut_straight_in_my_hand_turn_generator[1]

        # Check if I have the nut wrap or any wraps
        self.nut_wrap_or_any_wrap_in_my_hand_turn_generator = self.nut_wrap_or_any_wrap_in_my_hand_turn()
        self.nut_wrap_in_my_hand_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[0]
        self.nut_wrap_in_my_hand_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[1]
        self.any_wrap_in_my_hand_turn1 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[2]
        self.any_wrap_in_my_hand_turn2 = self.nut_wrap_or_any_wrap_in_my_hand_turn_generator[3]

        """
        (R)!!!!! 
        Had an excellent idea on how to code what I have. 
        1) Check both turns and look at what nuts are available (by using the functions I have written above)
        2) Then simply check how 'nutty' my hand is based on 1), and do my hand rating 6 to 4.
        it is as simple as that. 
        """
        # my hand ratings on turn dictionary
        self.hand_ratings_turn1 = dict()
        self.hand_ratings_turn2 = dict()

    @staticmethod
    def did_board_pair_on_turn(turn):
        """
        This function returns:
        1) If the board paired
        2) If the board paired the highest card.
        """
        turn_nums = [card[0] for card in turn]
        highest_num_on_turn = turn_nums[0]
        count_nums_on_turn = Counter(turn_nums)  # Counter(10: 2, 7: 1, 4: 1})

        if len(set(turn_nums)) < 4:
            return True, True if count_nums_on_turn[highest_num_on_turn] >= 2 else False  # this returns True, True or True, False
        return False, False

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

    def flush_completed_on_turn(self):
        """
        This function will return:
        1) if there is a flush completed on turn
        2) nut flush nums
        3) nut flush suit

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

        # Nullify if board is paired
        if self.did_board_pair_on_turn1:
            is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1 = False, None, None
        if self.did_board_pair_on_turn2:
            is_flush_completed_turn2, nut_flush_nums_turn2, nut_flush_suit_turn2 = False, None, None

        return is_flush_completed_turn1, nut_flush_nums_turn1, nut_flush_suit_turn1, is_flush_completed_turn2, nut_flush_nums_turn2, nut_flush_suit_turn2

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
            # Next two lines removes duplicates
            two_card_completing_straights.sort(reverse=True)
            list(two_card_completing_straights for two_card_completing_straights,_ in itertools.groupby(two_card_completing_straights))
            for pos, two_card in enumerate(two_card_completing_straights):
                two_card_completing_straights[pos] = sorted(two_card, reverse=True)
            return True, two_card_completing_straights
        return False, two_card_completing_straights

    def two_cards_completing_AKQJ10_straight_turn(self):
        """Returns all two card combinations that make the nut straight AKQJ10.
        Note one edge-ish case is if we have AKQ10 for example, or any four of the five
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
            two_cards_completing_AKQJ10_straight_turn1 = list(AKQJ10_numbers - turn1_nums_in_AKQJ10)
        if count_of_num_in_AKQJ10_turn2 == 3:
            two_cards_completing_AKQJ10_straight_turn2 = list(AKQJ10_numbers - turn2_nums_in_AKQJ10)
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

        return is_any_flush_draw_on_turn1, list_of_nut_flush_draw_num_suit_on_turn1, is_any_flush_draw_on_turn2, list_of_nut_flush_draw_num_suit_on_turn2

    def is_flush_draw_in_my_hand(self):
        flush_draw_in_my_hand_turn1 = False
        flush_draw_in_my_hand_turn2 = False
        nut_flush_draw_in_my_hand_turn1 = False
        nut_flush_draw_in_my_hand_turn2 = False
        index_of_flush_suit_in_my_hand = None
        # Check if I have any flush draw
        for suit in self.list_of_nut_flush_draw_num_suit_on_turn1:
            if self.suit_list.count(suit[1]) >= 2:
                flush_draw_in_my_hand_turn1 = True
        for suit in self.list_of_nut_flush_draw_num_suit_on_turn2:
            if self.suit_list.count(suit[1]) >= 2:
                flush_draw_in_my_hand_turn2 = True
        # Check if I have nut flush draw
        if flush_draw_in_my_hand_turn1:
            for nut_flush_num, nut_flush_suit in self.list_of_nut_flush_draw_num_suit_on_turn1:  # could be two flush draws on turn, so need to loop
                flush_suit_in_my_hand = True if nut_flush_suit in self.suit_list else False
                if flush_suit_in_my_hand:
                    index_of_flush_suit = []
                    for pos, suit in enumerate(self.suit_list):
                        # I need to loop over to get all indexes- as there are edge cases where by just taking the first index of the suit you will miss things
                        if suit == nut_flush_suit:
                            index_of_flush_suit.append(pos)
                    if index_of_flush_suit:
                        for index in index_of_flush_suit:
                            if self.num_list[index] == nut_flush_num:
                                nut_flush_draw_in_my_hand_turn1 = True
                                break

        if flush_draw_in_my_hand_turn2:
            for nut_flush_num, nut_flush_suit in self.list_of_nut_flush_draw_num_suit_on_turn2:  # could be two flush draws on turn, so need to loop
                flush_suit_in_my_hand = True if nut_flush_suit in self.suit_list else False
                if flush_suit_in_my_hand:
                    index_of_flush_suit = []
                    for pos, suit in enumerate(self.suit_list):
                        # I need to loop over to get all indexes- as there are edge cases where by just taking the first index of the suit you will miss things
                        if suit == nut_flush_suit:
                            index_of_flush_suit.append(pos)
                    if index_of_flush_suit:
                        for index in index_of_flush_suit:
                            if self.num_list[index] == nut_flush_num:
                                nut_flush_draw_in_my_hand_turn2 = True
                                break

        return flush_draw_in_my_hand_turn1, flush_draw_in_my_hand_turn2, nut_flush_draw_in_my_hand_turn1, nut_flush_draw_in_my_hand_turn2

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

    @staticmethod
    def any_wrap_draw_on_turn(turn):
        """
        This function returns
        1) if there is a wrap draw possible on the turn
        2) A lit of all 3 card wrap combinations

        I thought about writing a function for straight draw, but not worth it - not enough equity to play it;
        even if you have a pure wrap draw on turn, you are only 25% at best to hit it on the river.

        Also, haven't considered lower wrap with ace! E.g. if 14 13 5 2 ; I consider 4,3,1 to be a wrap, but I need
        to map 1 to ACE! - something to do in future.

        Also, note that I think in some cases we go over 14, and some go under 1 but that's okay -
        it just won't be found in my hand (num_list), so it gets ignored.
        """
        turn_nums = [card[0] for card in turn]
        three_card_wrap_combis_on_turn = []

        # 12 8 3 2 or 12 9 5 4 or 12 11 6 2 - 3 gapper wrap
        if turn_nums[0] - turn_nums[1] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[0]-3])
        if turn_nums[1] - turn_nums[2] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[1]-3])
        if turn_nums[2] - turn_nums[3] == 4:
            three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[2]-2, turn_nums[2]-3])

        # 10 7 5 2 - the third card must be 5 or lower or a made straight is on board - 2 gapper wrap
        if turn_nums[0] - turn_nums[1] == 3 and turn_nums[1] - turn_nums[2] > 1:
            if not turn_nums[0] == 14:
                three_card_wrap_combis_on_turn.append([turn_nums[0]+1, turn_nums[0]-1, turn_nums[0]-2])
                three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[1]-1])
            else:
                # edge case, if first card on flop is 14, we can't wrap higher than it
                three_card_wrap_combis_on_turn.append([turn_nums[0]-1, turn_nums[0]-2, turn_nums[2]-1])
        # 13 8 5 2 - first card must be larger than 9 and fourth card mus be smaller tha 4, otherwise made straight is on board
        if turn_nums[1] - turn_nums[2] == 3 and turn_nums[0] - turn_nums[1] > 1 and turn_nums[2] - turn_nums[3] > 1:
            # no edge case possible, turn_nums[0] cannot be 14 or 13 and for the above condition to be met
            three_card_wrap_combis_on_turn.append([turn_nums[1]+1, turn_nums[1]-1, turn_nums[1]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[1]-1, turn_nums[1]-2, turn_nums[2]-1])
        # 14 13 7 4
        if turn_nums[2] - turn_nums[3] == 3 and turn_nums[1] - turn_nums[2] > 1:
            three_card_wrap_combis_on_turn.append([turn_nums[2]+1, turn_nums[2]-1, turn_nums[2]-2])
            three_card_wrap_combis_on_turn.append([turn_nums[2]-1, turn_nums[2]-2, turn_nums[3]-1])

        # 14 13 4 2 or 14 9 8 2 or 14 9 3 2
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
        if not three_card_wrap_combis_on_turn:
            return False, []
        return True, three_card_wrap_combis_on_turn

    #--------------------------------------------------------------------------------------------------
    """
    Above outlines everything that is possible on the turn. 
    Below, I will compare my hand to what is possible and rate how nutted my hand is on the turn.
    """

    def is_board_paired_on_turn(self):
        """
        This function will:
        1) see if board is paired on turn
        2) if so, if I have any of it and add it to the rating.

        As with all other ratings, I'll keep it as 7 and 5's.
        Where 7 is the coconuts, and 5 can vary but it is a hand with equity, BUT CAN BE DOMINATED.
        """
        self.hand_ratings_turn1['board_paired'] = 0
        self.hand_ratings_turn2['board_paired'] = 0

        turn1_nums = [card[0] for card in self.turn1]
        turn2_nums = [card[0] for card in self.turn2]

        did_board_pair_on_turns = [self.did_board_pair_on_turn1, self.did_board_pair_on_turn2]
        board_pair_top_card_turns = [self.board_pair_top_card_turn1, self.board_pair_top_card_turn2]
        turn_nums = [turn1_nums, turn2_nums]
        hand_ratings_turns = [self.hand_ratings_turn1, self.hand_ratings_turn2]

        for one_of_two_turns in range(2):
            # Analyse whether each turn is paired and if we have anything
            if did_board_pair_on_turns[one_of_two_turns]:
                if one_of_two_turns == 0:
                    print('board is paired on turn1')
                    logger.info('board is paired on turn1')
                elif one_of_two_turns == 1:
                    print('board is paired on turn2')
                    logger.info('board is paired on turn2')
                if board_pair_top_card_turns[one_of_two_turns]:
                    # top card paired 10 10 7 5
                    if turn_nums[one_of_two_turns][1] in self.num_list and turn_nums[one_of_two_turns][2] in self.num_list:
                        hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # nut house, 10 7
                    elif turn_nums[one_of_two_turns][1] in self.num_list and turn_nums[one_of_two_turns][3] in self.num_list:
                        if turn_nums[one_of_two_turns][2] != turn_nums[one_of_two_turns][3]:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 5  # second nut house, 10 5
                        else:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # nut house, 10 7 (board is 10 10 7 7 in this case)
                    # 7 7 4 4
                    elif turn_nums[one_of_two_turns].count(turn_nums[one_of_two_turns][2]) == 2:
                        # Check if I have quads, i.e. 4 4 in this case
                        if self.num_list.count(turn_nums[one_of_two_turns][2]) == 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7
                    # trips
                    elif turn_nums[one_of_two_turns][1] in self.num_list:
                        hand_ratings_turns[one_of_two_turns]['board_paired'] = 5

                else:
                    # middle card paired  10 7 7 5
                    if turn_nums[one_of_two_turns][1] == turn_nums[one_of_two_turns][2]:
                        if self.num_list.count(turn_nums[one_of_two_turns][0]) >= 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # overhouse, 10 10
                        elif self.num_list.count(turn_nums[one_of_two_turns][1]) == 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # quads, 7 7
                        elif turn_nums[one_of_two_turns][0] in self.num_list and turn_nums[one_of_two_turns][1] in self.num_list:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 6.5   # 'nutish' house as overhouse is available, 10 7
                        elif turn_nums[one_of_two_turns][1] in self.num_list and turn_nums[one_of_two_turns][2] in self.num_list:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 5  # lower house, 7 5
                        elif turn_nums[one_of_two_turns][1] in self.num_list:  # trips
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 5
                    # bottom card paired  10 7 5 5
                    elif turn_nums[one_of_two_turns][2] == turn_nums[one_of_two_turns][3]:
                        if self.num_list.count(turn_nums[one_of_two_turns][2]) == 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # quads, 5 5
                        elif self.num_list.count(turn_nums[one_of_two_turns][0]) >= 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # overhouse, 10 10
                        elif self.num_list.count(turn_nums[one_of_two_turns][1]) >= 2:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 7  # overhouse, 7 7
                        elif turn_nums[one_of_two_turns][0] in self.num_list and turn_nums[one_of_two_turns][2] in self.num_list:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 6.5  # nut house with overhouse available 10, 5
                        elif turn_nums[one_of_two_turns][1] in self.num_list and turn_nums[one_of_two_turns][2] in self.num_list:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 5  # lower house, 7 5
                        elif turn_nums[one_of_two_turns][2] in self.num_list:
                            hand_ratings_turns[one_of_two_turns]['board_paired'] = 5  # trips

                # underhouse
                if not hand_ratings_turns[one_of_two_turns].get('board_paired'):
                    if one_of_two_turns == 0:
                        for num in turn1_nums:
                            if self.num_list.count(num) >= 2:
                                hand_ratings_turns[one_of_two_turns]['board_paired'] = 6
                    if one_of_two_turns == 1:
                        for num in turn2_nums:
                            if self.num_list.count(num) >= 2:
                                hand_ratings_turns[one_of_two_turns]['board_paired'] = 6

    def is_flush_completed_on_turn(self):
        """
        This function will:
        1) see if either board has a completed flush
        2) if so, if I have any of it and add it to the rating.

        Nut flush will rate it a 7 of course, ever other flush will be rated 5.
        Might be worth making a list of higher flushes and rate them 6, but not sure as I only want to
        play nuts, esp with flush.
        """
        self.hand_ratings_turn1['made_flush'] = 0
        self.hand_ratings_turn2['made_flush'] = 0

        my_hand = list(zip(self.num_list, self.suit_list))
        if self.did_flush_completed_on_turn1:
            print('flush is completed on turn1')
            logger.info('flush is completed on turn1')
            if (self.nut_flush_nums_turn1, self.nut_flush_suit_turn1) in my_hand:
                self.hand_ratings_turn1['made_flush'] = 7
            elif self.suit_list.count(self.nut_flush_suit_turn1) >= 2:
                self.hand_ratings_turn1['made_flush'] = 5
        if self.did_flush_completed_on_turn2:
            print('flush is completed on turn2')
            logger.info('flush is completed on turn2')
            if (self.nut_flush_nums_turn2, self.nut_flush_suit_turn2) in my_hand:
                self.hand_ratings_turn2['made_flush'] = 7
            elif self.suit_list.count(self.nut_flush_suit_turn2) >= 2:
                self.hand_ratings_turn2['made_flush'] = 5

        # Check if I actually have the flush and not just the nut flush card!
        if self.suit_list.count(self.nut_flush_suit_turn1) < 2:
            self.hand_ratings_turn1['made_flush'] = 0
        if self.suit_list.count(self.nut_flush_suit_turn2) < 2:
            self.hand_ratings_turn2['made_flush'] = 0

        # Nullification: if board is paired, rate flush as None
        if self.did_board_pair_on_turn1:
            self.hand_ratings_turn1['made_flush'] = 0
        if self.did_board_pair_on_turn2:
            self.hand_ratings_turn2['made_flush'] = 0

    def is_straight_completed_on_turn(self):
        """
        This function will:
        1) see if either board has a completed straight, if so use the list of two card combis to;
        2) see if I have any of it and add it to the rating.

        1. Nut straight:
        - On rainbow board: 6.5
        - On flush board if I have flush redraw 6.5, if not then 6
        - Nut straight with set on any board 6.5
        - Lower straights hit on turn, i.e. not completed on flop 5 (I've left out the not completed on flop part)

        Food for thought:
        N.B. One thing to consider is that if there is a flush draw on board it is actually not bad, because others
        may be just drawing to the flush only and not have the straight, in which case I am DOMINATING.
        So having just the straight is strong, especially with one card to come. Matters a lot what I have on other board.

        N.B. In this function, where I check if any two_card combis are in my hand, if a two_card_combi consists of
        # a 1, I will check if I have a 14 in my hand, because this is a 1!
        """
        self.hand_ratings_turn1['made_straight'] = 0
        self.hand_ratings_turn2['made_straight'] = 0

        if self.did_straight_complete_on_turn1:
            # temporarily add a 1 to self.num_list if i have a 14 in my hand
            # take it out right at the end of this function
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn1 and all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn1[0]):
                if not self.is_flush_draw_on_turn1:
                    # nut straight on rainbow board
                    self.hand_ratings_turn1['made_straight'] = 6.5
                else:
                    # nut straight on flush draw board
                    if self.is_flush_draw_in_my_hand_turn1:
                        self.hand_ratings_turn1['made_straight'] = 6.5
                    else:
                        self.hand_ratings_turn1['made_straight'] = 6

                if self.is_any_set_in_my_hand_turn1:
                    # nut straight with set in my hand
                    self.hand_ratings_turn1['made_straight'] = 6.5

            # here if I have some (not the nut) straight
            else:
                for two_card_combi in self.two_card_combi_completing_straight_on_turn1:
                    if all(card in self.num_list for card in two_card_combi):
                        self.hand_ratings_turn1['made_straight'] = 5

        if self.did_straight_complete_on_turn2:
            if 14 in self.num_list:
                self.num_list += [1]
            # Here if I have the nut straight
            if self.two_card_combi_completing_straight_on_turn2 and all(card in self.num_list for card in self.two_card_combi_completing_straight_on_turn2[0]):
                if not self.is_flush_draw_on_turn2:
                    # nut straight on rainbow board
                    self.hand_ratings_turn2['made_straight'] = 6.5
                else:
                    # nut straight on flush draw board
                    if self.is_flush_draw_in_my_hand_turn2:
                        self.hand_ratings_turn2['made_straight'] = 6.5
                    else:
                        self.hand_ratings_turn2['made_straight'] = 6

                if self.is_any_set_in_my_hand_turn2:
                    # nut straight with set in my hand
                    self.hand_ratings_turn2['made_straight'] = 6.5

            # here if I have some (not the nut) straight
            else:
                for two_card_combi in self.two_card_combi_completing_straight_on_turn2:
                    if all(card in self.num_list for card in two_card_combi):
                        self.hand_ratings_turn2['made_straight'] = 5

        # NULLIFICATION: if board paired or flush completed , if so rate made straight as 0
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            self.hand_ratings_turn1['made_straight'] = 0
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            self.hand_ratings_turn2['made_straight'] = 0

        if 1 in self.num_list:
            self.num_list.remove(1)

    def top_two_pair(self):
        """
        Returns True if I have top two pair.
        """
        turn1_top_two_pair_in_my_hand = False
        turn2_top_two_pair_in_my_hand = False
        turn1_nums = [card[0] for card in self.turn1]
        turn1_pair1, turn1_pair2 = turn1_nums[0], None
        turn2_nums = [card[0] for card in self.turn2]
        turn2_pair1, turn2_pair2 = turn2_nums[0], None
        for num in turn1_nums:
            if num != turn1_pair1:
                turn1_pair2 = num
                break
        for num in turn1_nums:
            if num != turn1_pair1:
                turn2_pair2 = num
                break
        if turn1_pair1 in self.num_list and turn1_pair2 in self.num_list:
            turn1_top_two_pair_in_my_hand = True
        if turn2_pair1 in self.num_list and turn2_pair2 in self.num_list:
            turn2_top_two_pair_in_my_hand = True

        # Nullify two pair if board is paired or flush completed
        if self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1:
            turn1_top_two_pair_in_my_hand = False
        if self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2:
            turn2_top_two_pair_in_my_hand = False

        return turn1_top_two_pair_in_my_hand, turn2_top_two_pair_in_my_hand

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
        nut_wrap_in_my_hand_turn2 = False
        any_wrap_in_my_hand_turn1 = False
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

        return nut_wrap_in_my_hand_turn1, nut_wrap_in_my_hand_turn2, any_wrap_in_my_hand_turn1, any_wrap_in_my_hand_turn2

    def set_on_turn(self):
        """
        This function will return:
        1) if I have a set and what set it is (this will be used for combo draw function below)
        returns 'top_set' or 'middle_set' or 'bottom_set' or None.

        It will also fill in my hand rating dictionary with the strength of my set relative to the board,
        if I have a set of course.
        It will only consider cases where the board is not completed. For completed boards I will
        consider it in the combo function below.

        The way I consider the sets is I remove all duplicate cards in turn_nums.
        Then the first card is considered 'top set' if I have two of them.
        Second card (if there is a second card, which there normally will be unless there's quads on the turn) is 'middle set'.
        And any other set after that is 'bottom set'.

        STRATEGY TO PLAY:
        - Top set no made straight or flush 6.75
        - Middle or bottom set no made straight or flush 6 if no aggression on flop
        (TO DO LATER: add who was aggressor on previous street) - for now I just rate middle bottom set a 6.
        - Any set on made flush 5
        """
        self.hand_ratings_turn1['set_with_nothing_completed'] = 0
        self.hand_ratings_turn1['set_with_something_completed'] = 0
        self.hand_ratings_turn2['set_with_nothing_completed'] = 0
        self.hand_ratings_turn2['set_with_something_completed'] = 0

        # Set on a board where no flush or straight completed
        if not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            if self.is_top_set_in_my_hand_turn1:
                self.hand_ratings_turn1['set_with_nothing_completed'] = 6.75
            elif self.is_any_set_in_my_hand_turn1:
                self.hand_ratings_turn1['set_with_nothing_completed'] = 6
        # set on a made straight/flush board
        elif any([self.did_flush_completed_on_turn1, self.did_straight_complete_on_turn1]) and self.is_any_set_in_my_hand_turn1:
            self.hand_ratings_turn1['set_with_something_completed'] = 5

        # Set on a board where no flush or straight completed
        if not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            if self.is_top_set_in_my_hand_turn2:
                self.hand_ratings_turn2['set_with_nothing_completed'] = 6.75
            elif self.is_any_set_in_my_hand_turn2:
                self.hand_ratings_turn2['set_with_nothing_completed'] = 6
        # set on a made straight/flush board
        elif any([self.did_flush_completed_on_turn2, self.did_straight_complete_on_turn2]) and self.is_any_set_in_my_hand_turn2:
            self.hand_ratings_turn2['set_with_something_completed'] = 5

        # Nullify if board paired - means I will have some house, which is dealt in another function, so nullify here
        if self.did_board_pair_on_turn1:
            self.hand_ratings_turn1['set_with_nothing_completed'] = 0
            self.hand_ratings_turn1['set_with_something_completed'] = 0
        if self.did_board_pair_on_turn2:
            self.hand_ratings_turn2['set_with_nothing_completed'] = 0
            self.hand_ratings_turn2['set_with_something_completed'] = 0

    def is_flush_draw_on_turn(self):
        """
        This function will return:
        1) If there is a flush draw on turn
        2) If I have any flush draw; if I have 'nut' or 'some' flush draw
        """
        flush_draw_on_turn1 = None
        flush_draw_on_turn2 = None

        my_hand = map(list, list(zip(self.num_list, self.suit_list)))
        if self.is_flush_draw_on_turn1:
            flush_draw_suit = [fd_suit[1] for fd_suit in self.list_of_nut_flush_draw_num_suit_on_turn1]  # just to identify 'some' flush draws
            if any(flush_draw in my_hand for flush_draw in self.list_of_nut_flush_draw_num_suit_on_turn1):
                flush_draw_on_turn1 = 'nut'
            elif self.suit_list.count(flush_draw_suit[0]) >= 2:
                flush_draw_on_turn1 = 'some'
            elif len(flush_draw_suit) > 1 and not self.hand_ratings_turn1.get('flush_draw'):
                if self.suit_list.count(flush_draw_suit[1]) >= 2:
                    flush_draw_on_turn1 = 'some'
        my_hand = map(list, list(zip(self.num_list, self.suit_list)))  # need to have it twice; do not remove this line
        if self.is_flush_draw_on_turn2:
            flush_draw_suit = [fd_suit[1] for fd_suit in self.list_of_nut_flush_draw_num_suit_on_turn2]
            if any(flush_draw in my_hand for flush_draw in self.list_of_nut_flush_draw_num_suit_on_turn2):
                flush_draw_on_turn2 = 'nut'
            elif self.suit_list.count(flush_draw_suit[0]) >= 2:
                flush_draw_on_turn2 = 'some'
            elif len(flush_draw_suit) > 1 and not self.hand_ratings_turn2.get('flush_draw'):
                if self.suit_list.count(flush_draw_suit[1]) >= 2:
                    flush_draw_on_turn2 = 'some'

        # check if board paired, if so rate flush draw as None
        flush_draw_on_turn1 = None if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1) else flush_draw_on_turn1
        flush_draw_on_turn2 = None if (self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2) else flush_draw_on_turn2
        return flush_draw_on_turn1, flush_draw_on_turn2

    def is_wrap_draw_on_turn(self):
        """
        This function will return:
        1) If there is a wrap draw on turn
        2) If I have any wrap draw, if I have 'nut' or 'some' wrap
        """
        wrap_on_turn1 = None
        wrap_on_turn2 = None
        if self.is_wrap_draw_on_turn1:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn1[0]):
                wrap_on_turn1 = 'nut'
            else:
                for two_card_combi in self.list_of_all_three_card_wrap_combi_turn1:
                    if all(card in self.num_list for card in two_card_combi):
                        wrap_on_turn1 = 'some'
        if self.is_wrap_draw_on_turn2:
            if all(card in self.num_list for card in self.list_of_all_three_card_wrap_combi_turn2[0]):
                wrap_on_turn2 = 'nut'
            else:
                for two_card_combi in self.list_of_all_three_card_wrap_combi_turn2:
                    if all(card in self.num_list for card in two_card_combi):
                        wrap_on_turn2 = 'some'
        # check if board paired or flush completed, if so rate wrap draw as None
        wrap_on_turn1 = None if (self.did_board_pair_on_turn1 or self.did_flush_completed_on_turn1 or self.did_straight_complete_on_turn1) else wrap_on_turn1
        wrap_on_turn2 = None if (self.did_board_pair_on_turn2 or self.did_flush_completed_on_turn2 or self.did_straight_complete_on_turn2) else wrap_on_turn2
        return wrap_on_turn1, wrap_on_turn2

    def combo_draw(self):
        """
        This function will consider the combination of hands with flush and wrap draws.

        By itself, highest I will rate any draw is 6.6 (and not 7), because it still can BRICK! - esp with one card to come; play conservative.
        Also, because I will always bet 7's so it's not right to rate draw a 7 as I generally don't want to bet with it unless sth strong on other board.

        COMBO DRAWS:
        - Nut flush + any wrap 6.5
        - Any wrap any flush 6
        - Double wrap on rainbow 6.5 (TO DO: NEED TO ADD)

        - Nut flush draw + set 6.5
        - Nut flush draw + top two pair (no flush or straight completed) 6.5

        INDIVIDUAL DRAWS:
        - Nut flush draw only 5
        - Wrap draw only 5
        """
        wrap_draw_on_turn1, wrap_draw_on_turn2 = self.is_wrap_draw_on_turn()
        flush_draw_on_turn1, flush_draw_on_turn2 = self.is_flush_draw_on_turn()
        self.set_on_turn()

        self.hand_ratings_turn1['combo_draw'] = 0
        self.hand_ratings_turn2['combo_draw'] = 0

        # Wrap + flush combi draw turn1
        if flush_draw_on_turn1 == 'nut' and wrap_draw_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(6.5, self.hand_ratings_turn1['combo_draw'])
        if flush_draw_on_turn1 and wrap_draw_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(5, self.hand_ratings_turn1['combo_draw'])
        # Nullify above wrap + flush combi if board is paired
        if self.did_board_pair_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = 0
        # Set + flush combi draw
        if self.is_top_set_in_my_hand_turn1 and flush_draw_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(6.5, self.hand_ratings_turn1['combo_draw'])
        if self.is_any_set_in_my_hand_turn1 and flush_draw_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(5, self.hand_ratings_turn1['combo_draw'])
        # Top two pair + nut flush draw (not straight or flush completed)
        if flush_draw_on_turn1 == 'nut' and self.is_top_two_pair_in_my_hand_turn1 and not self.did_flush_completed_on_turn1 and not self.did_straight_complete_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(6.5, self.hand_ratings_turn1['combo_draw'])
        # INDIVIDUAL DRAWS:
        if flush_draw_on_turn1 == 'nut':
            self.hand_ratings_turn1['combo_draw'] = max(5, self.hand_ratings_turn1['combo_draw'])
        if wrap_draw_on_turn1:
            self.hand_ratings_turn1['combo_draw'] = max(5, self.hand_ratings_turn1['combo_draw'])

        # Wrap + flush combi draw
        if flush_draw_on_turn2 == 'nut' and wrap_draw_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(6.5, self.hand_ratings_turn2['combo_draw'])
        elif wrap_draw_on_turn1 and flush_draw_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(5, self.hand_ratings_turn2['combo_draw'])
        # Nullify above wrap + flush combi if board is paired
        if self.did_board_pair_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = 0
        # Set + flush combi draw
        if self.is_top_set_in_my_hand_turn2 and flush_draw_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(6.5, self.hand_ratings_turn2['combo_draw'])
        if self.is_any_set_in_my_hand_turn2 and flush_draw_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(5, self.hand_ratings_turn2['combo_draw'])
        # Top two pair + nut flush draw (not straight or flush completed)
        if flush_draw_on_turn2 == 'nut' and self.is_top_two_pair_in_my_hand_turn2 and not self.did_flush_completed_on_turn2 and not self.did_straight_complete_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(6.5, self.hand_ratings_turn2['combo_draw'])

        # INDIVIDUAL DRAWS:
        if flush_draw_on_turn2 == 'nut':
            self.hand_ratings_turn2['combo_draw'] = max(5, self.hand_ratings_turn2['combo_draw'])
        if wrap_draw_on_turn2:
            self.hand_ratings_turn2['combo_draw'] = max(5, self.hand_ratings_turn2['combo_draw'])

    def is_straight_flush_on_turn(self):
        num_suit_list_combined = list(map(list, zip(self.num_list, self.suit_list)))
        for two_card_combi in self.two_card_straight_flush_on_turn_combis:  # [[8, 'C'], [7, 'C']]
            if all(combi in num_suit_list_combined for combi in two_card_combi):
                # just add it to one turn, hand rating of 7 with any other combo is a BET.
                self.hand_ratings_turn1['straight_flush'] = 7
        if self.hand_ratings_turn1.get('straight_flush') == None:
            self.hand_ratings_turn1['straight_flush'] = 0

    def my_hand_ratings_on_both_turns(self):
        # Fill out my hand ratings based on what is on board and what I have
        self.is_board_paired_on_turn()
        self.is_flush_completed_on_turn()
        self.is_straight_completed_on_turn()
        self.combo_draw()
        # self.set_on_turn() - this function is called inside combo_draw
        self.is_straight_flush_on_turn()

        print('##################   Breakdown what I have on turn   ########################:')
        print(f'hand rating on turn1 looks like: {self.hand_ratings_turn1}')
        logger.info(f'hand rating on turn1 looks like: {self.hand_ratings_turn1}')
        print(f'hand rating on turn2 looks like: {self.hand_ratings_turn2}')
        logger.info(f'hand rating on turn2 looks like: {self.hand_ratings_turn2}')

        # Before taking the max value below, convert None -> 0
        # Take this note away once I run bot and it doesn't break, I've set the default for all of them
        # to 0 instead of None

        # Add logic here to check both my hand ratings and then return 'BET', 'CALL' or 'FOLD'.
        hand_rating_on_turn1 = max(self.hand_ratings_turn1.values())
        hand_rating_on_turn2 = max(self.hand_ratings_turn2.values())

        print(f'highest hand rating on turn1 is: {hand_rating_on_turn1} and highest on turn2 is {hand_rating_on_turn2}')
        logger.info(f'hand_rating_on_turn1 is: {hand_rating_on_turn1} and hand_rating_on_turn2 is {hand_rating_on_turn2}')

        return hand_rating_on_turn1, hand_rating_on_turn2
