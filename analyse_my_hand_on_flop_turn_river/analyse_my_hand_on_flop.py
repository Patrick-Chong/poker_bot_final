import logging
logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(asctime)s, %(message)s',
                    datefmt='%Y-%m-%d,%H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger('amhof')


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

        # TO DO: If my SPR is <= 1.2 on the flop, then pot and go all in regardless, too shallow to do anything else

        # If it has been three-bet I'll assume opp is willing to go all-in, so make sure that the strength of
        # my hand is high enough to continue - in particular that I CANNOT be 'dead' on one board.
        # If my rating on both boards is e.g. 6 or above, then I know I can't be dead on either.
        if self.has_it_been_three_bet_or_more():
            if not all([(my_hand_rating_made_on_flop1 >= 6 or my_hand_rating_made_on_flop2 >= 6) and (
                    my_hand_rating_draw_on_flop1 >= 6 or my_hand_rating_draw_on_flop2 >= 6)]):
                return 'FOLD', False

        # BET and get it in
        # both made > 6.75 and > 6
        if my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_made_on_flop2 >= 6:
            return 'BET', True
        if my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_made_on_flop1 >= 6:
            return 'BET', True
        # both draw 6.75
        if my_hand_rating_draw_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 == 6.75:
            return 'BET', True
        # made 6.75 + draw >= 6
        if my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 >= 6:
            return 'BET', True
        if my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_draw_on_flop1 >= 6:
            return 'BET', True

        # bet if no one bet, else call
        # made 6.75 + any made hand on other board
        if (my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_made_on_flop2) or (my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_made_on_flop1):
            if not self.guy_to_right_bet_size:
                return 'BET', True
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', False

        # made 6.75 + draw 6 or 5.5
        if (my_hand_rating_made_on_flop1 == 6.75 and my_hand_rating_draw_on_flop2 in (6, 5.5)) or (my_hand_rating_made_on_flop2 == 6.75 and my_hand_rating_draw_on_flop1 in (6, 5.5)):
            if not self.guy_to_right_bet_size:
                return 'BET', True
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', False

        # any 6 + x combo
        if (my_hand_rating_made_on_flop1 >= 6 or my_hand_rating_draw_on_flop1 >= 6) and any([my_hand_rating_made_on_flop2, my_hand_rating_draw_on_flop2]):
            if not self.guy_to_right_bet_size:
                return 'BET', False
            else:
                # three-bet is handled above so if here I am facing just a BET
                return 'CALL', False

        if (my_hand_rating_made_on_flop2 == 6 or my_hand_rating_draw_on_flop2 == 6) and any([my_hand_rating_made_on_flop1, my_hand_rating_draw_on_flop1]):
            if not self.guy_to_right_bet_size:
                return 'BET', False
            else:
                # three-bet is handled above so if here I am facing a BET
                return 'CALL', False

        # check fold, my hand not strong enough to continue
        if not self.guy_to_right_bet_size:
            print('everyone checked behind me, so I am checking')
            logger.info('everyone checked behind me, so I am checking')
            return 'CALL', False
        else:
            print('someone bet, my hand is not strong enough to continue')
            logger.info('someone bet, my hand is not strong enough to continue')
            return 'FOLD', False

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

    #     Reminder:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
