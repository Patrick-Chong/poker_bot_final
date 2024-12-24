
import logging

from poker_bot_final.test_suite.test_analyse_my_hand_on_flop_turn_river.test_analyse_my_hand_on_flop import \
    has_it_been_three_bet

logging.getLogger('PIL').setLevel(logging.ERROR)
# Add any third party imports here
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('something1')

from poker_bot_final.analyse_my_hand_on_flop_turn_river.fill_my_hand_pre_flop import PreFlopHandCombinations


class ShouldWePlayThisPreFlopHand(PreFlopHandCombinations):

    def __init__(self, my_position, num_list, suit_list):
        PreFlopHandCombinations.__init__(self, my_position, num_list, suit_list)


    """
    Keep in mind I will play 99% of hands from positions 5 and 6.
    I think the most important thing is that the hand uses all 6 cards! - this constructs a high hand
    when we flop something. Of course a strong hand can miss the board completely too, but 
    when it hits you want ALL or most of the cards to play a part in the hand.

    Also remember I read that in Omaha, hands are made on the straight - so running cards are quite important - VERY! 

    I write these with DOMINATION in mind. 
    Having redraws to the nuts, and set over set, etc. 

    (R)!!! 
    Keep in mind what I read about being in position and playing less nutted hand because 
    you have the benefit of position, whereas if you play any hands OOP, you'll want to be nutted. 
    i.e. drawing to nut flush draw, as you don't have benefit of position and don't know as well 
    where you are vs. your opponent.
    """

    def does_my_hand_meet_5k_strat(self):
        """
        NEW £5k strategy options:
        self.four_high_cards_above_10_with_an_ace_f = self.four_high_cards_above_10_with_an_ace()
        self.double_suited_ace_or_king_with_one_ace_suited_f = self.double_suited_ace_or_king_with_one_ace_suited()
        self.triple_suited_to_ace_jack_f = self.triple_suited_to_ace_jack()
        self.double_suited_both_J_high_at_least_f = self.double_suited_both_J_high_at_least()
        self.wrap_to_ace_f = self.wrap_to_ace()
        self.number_of_wraps_to_at_least_9_f = self.number_of_wraps_to_at_least_9()
        self.high_pair_at_least_Q_f = self.high_pair_at_least_Q()
        self.no_of_pair_above_10_f = self.no_of_pair_above_10()  # returns an integer
        self.medium_pair_at_least_7_f = self.medium_pair_at_least_7()

        Combos (from screenshots directly):
        1) Double suited AK with:
            - 4 High running cards with ace
            - Two wraps one to ace + one high pair (10 or above)
            - One wrap to ace + one pair (Q high at least)
        2) Triple suited to AJ with:
            - One high pair (Q at least) + one wrap to ace
        3) Double suited A X (think if I want to make X suited to 10 high at least) with:
            - 4 High running cards with ace, one pair 10

        4)
        - Double suited to KJ, Two pair K J, 4 card wrap to Ace
        - Three pair K 10 9, double suited to K 10,

        Code the hands exactly as per above, then once you get the bot running you can consider lowering the
        threshold of hands to play.
        """
        # Combos of AK double suited
        if self.double_suited_ace_or_king_with_one_ace_suited_f:
            if self.wrap_to_ace_f and self.number_of_wraps_to_at_least_9_f >= 2 and self.no_of_pair_above_10_f >= 1:
                print('5k strat qualified: double suited AK + wrap to ace + no. of wrap to at least 9 high + one pair above 10')
                return True
            if self.wrap_to_ace_f and self.high_pair_at_least_Q_f:
                print('5k strat qualified: double suited AK + wrap to ace + one pair Q high')
                return True
        # Triple suited to AJ
        if self.triple_suited_to_ace_jack_f:
            if self.high_pair_at_least_Q_f and self.wrap_to_ace_f:
                print('5k strat qualified: triple suited to AJ + one pair Q high + wrap to ace')
                return True
        # Double suited to A X
        if self.single_suited_ace_f and self.double_suited_f:
            if self.four_high_cards_above_10_with_an_ace_f and self.medium_pair_at_least_7_f:
                print('5k strat qualified: Double suited one to ace + 4 cards above 10 + one pair 7 high')
                return True
        # Double suited to K J
        if self.single_suited_king_f and self.double_suited_both_J_high_at_least_f:
            if self.no_of_pair_above_10_f >= 2 and self.four_high_cards_above_10_with_an_ace_f:
                print('5k strat qualified: Double suited AJ + two pair above 10 + four high cards above 10')
                return True
        # Three pair
        if self.no_of_pair_above_10_f >= 2 and self.medium_pair_at_least_7_f >= 1:
            if self.double_suited_both_J_high_at_least_f:
                print('5k strat qualified: Two pair above 10 + one pair above 7 + double suited J high')
                return True
        # Two pairs 10 or above double suited
        if self.no_of_pair_above_10_f >= 2 and \
            (self.double_suited_both_J_high_at_least_f or self.four_running_cards_with_at_most_three_gap or
             self.three_running_cards_with_at_most_three_gaps_f):
            print('5k strat qualified: Two pair above 10 + double suited J high or four_running_cards_with_at_most_three_gap or three_running_cards_with_at_most_three_gaps_f')
            return True

        return False

    def extra_pre_flop_hands_to_play(self):
        """
        1) Pair of kings, double suited with one suited to king + Four running cards to king with one gap

        4) KK double suited with three lower running cards with a max gap of 2 between three cards.

        5) Suited ace with one high pair Q+

        6) Suited ace with two pair above 10

        8) Suited ace + pair + 3 card wrap that involves the pair (i.e. wrap plus pair!)

        These are hands I saw other pro's play like Vidi.
        x) AK Double suited with 4 medium running cards like 6 7 8 9, I think I'll make 5 the smallest card I'll play,
        ie 8 7 6 5 will be the smallest running 4 running combo I'll play.
        And I'll play it if it has at most 2 gaps between the running cards.
        (reference - see strong hands screenshots number 73)
        """
        # 1) Pair of kings, double suited with one suited to king + Four running cards to king with one gap
        if self.single_suited_pair_of_kings and self.four_running_cards_with_at_most_three_gap:
            print('extra_pre_flop_hand qualified: Scenario 1 Pair of kings, double suited with one suited to king + Four running cards to king with one gap')
            return True

        # 4) KK double suited with three lower running cards with a max gap of 3 between three cards.
        if self.single_suited_pair_of_kings and self.three_running_cards_with_at_most_three_gaps_f:
            print('extra_pre_flop_hand qualified: Scenario 4) double suited kings with lower running cards')
            return True

        # 5) # Suited ace with one high pair Q+
        if self.single_suited_ace_f and self.high_pair_at_least_Q_f:
            print('extra_pre_flop_hand qualified: Scenario 5) suited ace + one high pair Q high at least in my hand')
            return True

        # 6) Suited ace with two pair above 10
        if self.single_suited_ace_f and self.two_pair_at_least_10_f:
            print('extra_pre_flop_hand qualified: Scenario 6) suited ace + two pair at least 10 high in my hand')
            return True

        # 8) Suited ace + pair + 3 card wrap that involves the pair (i.e. wrap plus pair!)
        # e.g. A 10 10 9 7 2; flop 8 6 2 and 10 7 5
        # There is something stronger about having the pair in the wrap, than say having Q Q 10 9 7
        # Because more of the cards are taken! So the opp cannot have much of it, or if he does it's not as strong! at least on one of the boards
        if self.single_suited_ace_f and self.is_three_card_wrap_plus_pair_in_my_hand and self.medium_pair_at_least_7_f:
            print('extra_pre_flop_hand qualified: Scenario 8) suited ace + three card wrap plus pair in my hand + medium pair')
            return True

        # 9) All 6 cards connected
        if self.six_cards_connected:
            # This condition is met if any of the three following are True:
            # self.five_running_cards_one_gap_one_pair or self.six_running_cards_at_most_two_gaps or
            # self.four_card_wrap_with_at_most_one_gap_with_pair_double_suited_
            print('extra_pre_flop_hand qualified: 6 running cards in my hand')
            return True

        # AK suited with smaller cards that make a wrap with no more than one gap
        # eg AK 10 7 5 4 or AK 10 6 5 4
        if self.double_suited_ace_or_king_with_one_ace_suited_f and self.four_running_cards_with_at_most_three_gap:
            print('extra_pre_flop_hand qualified: double suited AK + three card wrap in my hand')
            return True

        return False


class RunPreFlop(PreFlopHandCombinations):

    def __init__(self, my_position, num_list, suit_list, big_blind, pot_size, guy_to_right_bet_size,
                 has_it_been_three_bet):
        PreFlopHandCombinations.__init__(self, my_position, num_list, suit_list)
        self.big_blind = big_blind
        self.pot_size = pot_size
        self.guy_to_right_bet_size = guy_to_right_bet_size
        self.has_it_been_three_bet = has_it_been_three_bet

    def limped_or_3_bet_to_me_pre_flop(self):
        """
        This function tells us whether it has been limped to us or has been three_bet behind or more.

        The way to calculate is to scan my button and see what the amount is to call.

        Then there is a running 'pot' amount, and it includes the bet I am facing.
        So if you subtract the amount I need to call from the running bet, you get a good idea of whether it's been
        bet, 3-bet or more.
        """
        if not self.guy_to_right_bet_size and not self.has_it_been_three_bet:
            return 'limped'
        elif self.guy_to_right_bet_size and not self.has_it_been_three_bet:
            return 'bet'
        elif self.has_it_been_three_bet:
            return 'three_bet'

    def action_pre_flop(self, limped_or_3_bet_to_me_pre_flop, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
        """
        N.B. I have given thought to playing in position pre_flop given my exploit and first_bettor rely on being in position.
        """
        premium_positions = (5, 6)
        # 1) Very strong hands- willing to get it all in pre_flop with these hands
        if self.double_suited_aces_f:
            print('I have double suited aces pre_flop!!!! BETTING')
            return 'BET'
        elif self.aces_with_other_high_cards_double_suited_f:
            print('I have aces double suited with only one suit to ace but with three other high unpaired cards in my hand, BETTING')
            return 'BET'
        elif self.double_suited_ace_or_king_with_one_ace_suited_f:
            if self.four_high_cards_above_10_with_an_ace_f:
                print('5k strat qualified: double suited AK + four cards above 10 with an ace')
                return 'BET'
        # Extra hand from December 2024 play where I am printing money in general
        # if my hand has 4 high running cards with ace and is suited to those cards with one suited to ace (or even not)
        # and I am in position 5 or 6 worth three-betting. Or calling a three-bet
        if self.four_high_cards_above_10_with_ace_double_suited_f:
            print('December 2024 pre_flop hand hit, so playing it')
            if self.my_position in premium_positions:
                if not self.has_it_been_three_bet:
                    return 'BET'
                else:
                    return 'CALL'
            else:
                if limped_or_3_bet_to_me_pre_flop == 'limped':
                    return 'BET'
                if limped_or_3_bet_to_me_pre_flop == 'bet':
                    return 'CALL'

        # 2) 5k strat hands
        elif does_my_hand_meet_5k_strat or self.aces_with_one_other_high_pair_double_suited_f:
            # I have thought about including my_position to this play, but I would act
            # the same in position or OOP.
            print('my hand met one of the pre_flop 5k strat')
            logger.info('my hand met one of the pre_flop 5k strat')

            if limped_or_3_bet_to_me_pre_flop == 'limped':
                return 'BET'  # I am betting
            elif limped_or_3_bet_to_me_pre_flop == 'bet':
                # TO DO: add here if I am in position to three-bettor call,
                # or if there are other players who have called, then call,
                # otherwise consider foldinig, being hu OOP is not ideal.
                return 'CALL'
            elif limped_or_3_bet_to_me_pre_flop == 'three_bet':
                return 'CALL'
            # elif limped_or_3_bet_to_me_pre_flop == 'four_bet':
                  # DO BELOW if/when I add four_bet
            #     # TO DO: FOLD HERE, ADD SPR consideration, if I've put more than 40% of
            #     # my stack in then just go with it.
            #     return 'FOLD'

        # 3) extra_pre_flop_hands_to_play
        elif extra_pre_flop_hands_to_play:
            print('my hand met the extra_hands to play pre_flop')
            logger.info('my hand met the extra_hands to play pre_flop')
            if self.my_position in premium_positions:
                if limped_or_3_bet_to_me_pre_flop == 'limped':
                    return 'BET'
                elif limped_or_3_bet_to_me_pre_flop == 'bet':
                    # TO DO: FOLD HERE, ADD SPR consideration, if I've put more than 40% of
                    # my stack in then just go with it.
                    return 'CALL'
            else:
                if limped_or_3_bet_to_me_pre_flop == 'limped':
                    return 'CALL'

        print('my hand did not meet criteria for 5k strat or extra_hands strat pre_flop, so folding')
        logger.info('my hand did not meet 5k strat or extra_hands strat pre_flop, so folding')
        return 'FOLD'

    def pre_flop_action(self, does_my_hand_meet_5k_strat, extra_pre_flop_hands_to_play):
        limped_or_3_bet_to_me_pre_flop = self.limped_or_3_bet_to_me_pre_flop()

        pre_flop_action = self.action_pre_flop(limped_or_3_bet_to_me_pre_flop, does_my_hand_meet_5k_strat,
                                               extra_pre_flop_hands_to_play)
        extra_information = dict()
        extra_information['opp_bet_pre_flop'] = False
        extra_information['opp_three_bet_pre_flop'] = False
        extra_information['i_bet_pre_flop'] = False

        # Record the action pre_flop in extra_information
        if pre_flop_action == 'BET':
            extra_information['i_bet_pre_flop'] = True

        if pre_flop_action == 'CALL':
            if limped_or_3_bet_to_me_pre_flop == 'bet':
                extra_information['opp_bet_pre_flop'] = True
            elif limped_or_3_bet_to_me_pre_flop in ('three_bet', 'four_bet'):
                extra_information['opp_three_bet_pre_flop'] = True
            else:  # limped_or_3_bet_to_me_pre_flop == limped
                extra_information['limped_pre_flop'] = True

        if not self.guy_to_right_bet_size and pre_flop_action == 'FOLD':
            # EDGE CASE: everyone checked to me, and I am big blind
            pre_flop_action = 'CALL'
        return pre_flop_action, extra_information


# x = RunPreFlop(6, [], [], 0.6)
# print(x.pre_flop_action())
