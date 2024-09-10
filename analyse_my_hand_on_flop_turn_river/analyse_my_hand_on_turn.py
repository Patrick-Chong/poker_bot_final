import logging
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

    def first_bettor_on_turn(self, hand_rating_on_turn1_made, hand_rating_on_turn2_made):
        """
        This function will cover the case where it is ***checked on the flop*** and I have something decent on one
        board and not much/nothing on the other board.
        Basically not enough for hand_rating to say 'BET'.

        #1) if all checked on flop and checked to me on turn and I hit any sort of house -> BET
        (I generalised this to any 6.5 rated hand, rather than just house but house was the intention)
        this will be better when I split DRAW and MADE strat on the turn, but for now any 6.5 rated, bet it if it was passive before me.
        X2 - twice this scenario was hit.

        """
        print(f'hand_rating_on_turn1_made inside first_bettor_on_turn function looks like: {hand_rating_on_turn1_made}')
        print(f'hand_rating_on_turn2_made inside first_bettor_on_turn function looks like: {hand_rating_on_turn2_made}')
        return hand_rating_on_turn1_made >= 6 or hand_rating_on_turn2_made >= 6

    def both_turn_combination_rating_check(self, hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                                           hand_rating_on_turn2_draw, AMHOF, AMHOT, turn1, turn2, extra_information, my_SPR):
        """
        #1.
        If I have AKQJ10 straight on turn (no board pair or flush completed), and two pair on other board
        where one of the cards is A or K OR top two pair with nothing completed in both cases, then BET and get it in.

        #2. If I have top set with nothing completed on one board and nothing is completed on other board.
        OR I was aggressor on flop OR I have something weak on other baord that could turn into something on the river.

        #2.5 TO DO BE added top set nothing completed one board, and anything weak on other board- like flush draw only.

        #3.
        If I have a set on one board with nothing completed and it is ONE-TONED straight or flush.
        And I also have a set on other board with straight completed.

        #6. if I have trips on the turn and it was checked around on the flop (not so sure about this one - I think better if board was not paired on the flop but
        on the turn it paired and I have trips. And other baord I have something decent/small or at least the board is not complete).
        (HAVEN'T ADDED 6 YET)
        # 6.5 or if I hit a house on the turn, and was checked on flop, and no house on flop

        #7. I have nut straight one board, and any set on other board (regardless if something is completed)

        #8. if SPR is less than 4 and I hit nut house on turn, OR I have aggressor on flop and had nut house then and have nut house now, then BET


        TO BE ADDED - ALL OF THE BELOW 4 SCENARIOS

        #4.  If I have big draws on both boards - see SPR in this vid, I think it is perfect to set up for jam on the river.
        Sometimes, if opp bet on turn, and nuts change on river and I missed, I still pot it, it is enough to get them to fold
        if it is a full pot bet.
        NEED TO SPLIT TURN INTO MADE AND DRAW!!! to code this

        #5. Straight completed on turn but not on flop? Here or exploit? - this is when I hit the flush but it is not the nut flush of course
        On exploit I should add it whether I have the flush or not!
        A bit of a painful one - I wanted to rate it here, but I can't really; well I could but I'd need to consider it with other things! Yepp I could actually.

        #7. If I have double wrap draw on rainbow (and also non-rainbow?)

        """
        nothing_completed_turn1 = True if (not AMHOT.did_board_pair_on_turn1 and not AMHOT.did_straight_complete_on_turn1 and not AMHOT.did_flush_completed_on_turn1) else False
        nothing_completed_turn2 = True if (not AMHOT.did_board_pair_on_turn2 and not AMHOT.did_straight_complete_on_turn2 and not AMHOT.did_flush_completed_on_turn2) else False

        turn1_weak_made_stuff_or_draw = True if any([AMHOT.turned_some_flush_turn1, AMHOT.turned_top_two_pair_turn1,
                                                     AMHOT.any_two_pair_in_my_hand_turn1, AMHOT.turned_some_wrap_draw_turn1]) else False
        turn2_weak_made_stuff_or_draw = True if any([AMHOT.turned_some_flush_turn1, AMHOT.turned_top_two_pair_turn2,
                                                     AMHOT.any_two_pair_in_my_hand_turn2, AMHOT.turned_some_wrap_draw_turn2]) else False
        flop1_one_toned = True if (AMHOT.is_flush_draw_on_turn1 and not AMHOT.two_card_combi_completing_straight_on_turn1) \
        or (not AMHOT.is_flush_draw_on_turn1 and AMHOT.two_card_combi_completing_straight_on_turn1) else False
        flop2_one_toned = True if (AMHOT.is_flush_draw_on_turn2 and not AMHOT.two_card_combi_completing_straight_on_turn2) \
            or (not AMHOT.is_flush_draw_on_turn2 and AMHOT.two_card_combi_completing_straight_on_turn2) else False

        # 1.
        if AMHOT.AKQJ10_nut_straight_in_my_hand_turn1:
            if nothing_completed_turn2:
                if AMHOT.turned_top_two_pair_turn2 or (AMHOT.any_two_pair_in_my_hand_turn2 and AMHOT.any_two_pair_with_A_K_top_pair_turn2):
                    return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
        if AMHOT.AKQJ10_nut_straight_in_my_hand_turn2:
            if nothing_completed_turn1:
                if AMHOT.turned_top_two_pair_turn1 or (AMHOT.any_two_pair_in_my_hand_turn1 and AMHOT.any_two_pair_with_A_K_top_pair_turn1):
                    return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

        # 2.
        if nothing_completed_turn1 and AMHOT.is_top_set_in_my_hand_turn1:
            if turn2_weak_made_stuff_or_draw:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
            if extra_information['i_bet_on_flop']:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
            if nothing_completed_turn2:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
        if nothing_completed_turn2 and AMHOT.is_top_set_in_my_hand_turn2:
            if turn1_weak_made_stuff_or_draw:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
            if extra_information['i_bet_on_flop']:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
            if nothing_completed_turn1:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

        # 3.
        if AMHOT.turned_some_set_no_made_straight_or_flush_turn1 and flop1_one_toned:
            if AMHOT.turned_some_set_with_something_completed_turn2:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
        if AMHOT.turned_some_set_no_made_straight_or_flush_turn2 and flop2_one_toned:
            if AMHOT.turned_some_set_with_something_completed_turn1:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

        # 6.5
        if not AMHOF.is_board_paired_on_flop1 and (AMHOT.turned_nut_house_with_overhouse_avail_turn1 or AMHOT.turned_second_nut_house_turn1) and extra_information['checked_on_flop']:
            return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
        if not AMHOF.is_board_paired_on_flop2 and (AMHOT.turned_nut_house_with_overhouse_avail_turn2 or AMHOT.turned_second_nut_house_turn2) and extra_information['checked_on_flop']:
            return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

        # 7.
        if AMHOT.turned_nut_straight_turn1 and (AMHOT.turned_some_set_with_something_completed_turn2 or AMHOT.turned_some_set_with_something_completed_turn2):
            return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw
        if AMHOT.turned_nut_straight_turn2 and (AMHOT.turned_some_set_with_something_completed_turn1 or AMHOT.turned_some_set_with_something_completed_turn1):
            return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

        # 8. if SPR is less than 4 and I hit nut house on turn, OR I have aggressor on flop and had nut house then and have nut house now, then BET
        if my_SPR <= 4:
            if AMHOT.turned_nut_house_turn1 and not AMHOF.nut_house_on_flop1:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw  # should we get it in?
            if AMHOT.turned_nut_house_turn2 and not AMHOF.nut_house_on_flop2:
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw  # should we get it in?
            if AMHOT.turned_nut_house_turn1 and AMHOF.nut_house_on_flop1 and (extra_information['i_bet_on_flop'] or extra_information['checked_on_flop']):
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw  # should we get it in?
            if AMHOT.turned_nut_house_turn2 and AMHOF.nut_house_on_flop2 and (extra_information['i_bet_on_flop'] or extra_information['checked_on_flop']):
                return 6, 6.5, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw  # should we get it in?

        return hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw

    def analyse_action_on_turn(self, hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                               hand_rating_on_turn2_draw, extra_information, AMHOF, AMHOT, turn1, turn2, my_SPR):

        # both_hands_turn...
        hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw, hand_rating_on_turn1_draw2 = self.both_turn_combination_rating_check(
            hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, AMHOF, AMHOT, turn1, turn2, extra_information, my_SPR)

        # BET/get in RATINGS
        if hand_rating_on_turn1_made == 7 or hand_rating_on_turn2_made == 7:
            return 'BET', False
        if (hand_rating_on_turn1_made == 6.75 and (hand_rating_on_turn2_made >= 6.75 or hand_rating_on_turn2_draw >= 6.75)) or \
                (hand_rating_on_turn2_made == 6.75 and (hand_rating_on_turn1_made >= 6.75 or hand_rating_on_turn1_draw >= 6.75)):
            return 'BET', False

        # BET if not BET or CALL a bet, (call a thee-bet?- only one card to come)
        if hand_rating_on_turn1_made >= 6:
            if hand_rating_on_turn2_made >= 6 or hand_rating_on_turn2_draw >= 6:
                return 'BET', False
        if hand_rating_on_turn2_made >= 6:
            if hand_rating_on_turn1_made >= 6 or hand_rating_on_turn1_draw >= 6:
                return 'BET', False

        if not self.guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False
