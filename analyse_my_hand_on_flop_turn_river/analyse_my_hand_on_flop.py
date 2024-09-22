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
        Options here:
        - hand_ratings_flop1_made;
            - 'made_hand_wont_change'
            - 'made_hand_unlikely_to_change'
            - 'made_hand_vulnerable'
            - 'made_hand_but_pot_dominated'
            - 'dead_on_flop'
        - hand_ratings_flop1_draw;
            - 'nutted_draw'
            - 'monster_draw'

        N.B.!!!
        As a reminder, look at ''both_flop_combination_rating_check'' - this also rated my hands in special cases,
        where one hand is super strong and other is not as strong.
        """

        # TO DO: If my SPR is <= 1.2 on the flop, then pot and go all in regardless, too shallow to do anything else

        flop1_made = dict(made_hand_wont_change=False, made_hand_unlikely_to_change=False, made_hand_vulnerable=False,
                          made_hand_but_pot_dominated=False, dead_on_flop=False)
        flop1_draw = dict(nutted_draw=False, big_combo_draw=False, monster_draw=False)
        flop2_made = dict(made_hand_wont_change=False, made_hand_unlikely_to_change=False,
                          made_hand_vulnerable=False,
                          made_hand_but_pot_dominated=False, dead_on_flop=False)
        flop2_draw = dict(nutted_draw=False, big_combo_draw=False, monster_draw=False)

        # identify what I have in flop1_made
        for made_hands in my_hand_rating_made_on_flop1:
            for hand in my_hand_rating_made_on_flop1[made_hands]:
                if my_hand_rating_made_on_flop1[made_hands][hand]:
                    flop1_made[made_hands] = True
                    break
        for made_hands in my_hand_rating_draw_on_flop1:
            for hand in my_hand_rating_draw_on_flop1[made_hands]:
                if my_hand_rating_draw_on_flop1[made_hands][hand]:
                    flop1_draw[made_hands] = True
                    break
        for made_hands in my_hand_rating_made_on_flop2:
            for hand in my_hand_rating_made_on_flop2[made_hands]:
                if my_hand_rating_made_on_flop2[made_hands][hand]:
                    flop2_made[made_hands] = True
                    break
        for made_hands in my_hand_rating_draw_on_flop2:
            for hand in my_hand_rating_draw_on_flop2[made_hands]:
                if my_hand_rating_draw_on_flop2[made_hands][hand]:
                    flop2_draw[made_hands] = True
                    break
        flop1_all_hands = flop1_made
        flop1_all_hands.update(flop1_draw)
        flop2_all_hands = flop2_made
        flop2_all_hands.update(flop2_draw)

        action_to_take = 'FOLD'
        check_call = False
        bet_if_checked_to_me_otherwise_call = False

        # 0.5
        # N.B. Second argument returned is check-raise; default all to False for now
        if flop1_made['made_hand_wont_change'] or flop2_made['made_hand_wont_change']:
            action_to_take = 'BET'

        # 1 + anything
        if flop1_all_hands['made_hand_unlikely_to_change'] and any(flop2_all_hands.values()):
            action_to_take = 'BET'
        if flop2_all_hands['made_hand_unlikely_to_change'] and any(flop1_all_hands.values()):
            action_to_take = 'BET'

        # 2 + (2.5, 3, 4)
        if flop1_all_hands['made_hand_vulnerable'] and any([flop2_all_hands.get('made_hand_but_pot_dominated'), flop2_all_hands.get('nutted_draw'),
                                                       flop2_all_hands.get('monster_draw')]):
            bet_if_checked_to_me_otherwise_call = True
        if flop2_all_hands['made_hand_vulnerable'] and any([flop1_all_hands.get('made_hand_but_pot_dominated'), flop1_all_hands.get('nutted_draw'),
                                                       flop1_all_hands.get('monster_draw')]):
            bet_if_checked_to_me_otherwise_call = True

        # 4 + 4
        if flop1_all_hands['monster_draw'] and flop2_all_hands['monster_draw']:
            bet_if_checked_to_me_otherwise_call = True
        # 3 + 4
        if flop1_all_hands['monster_draw'] and flop2_all_hands['nutted_draw']:
            check_call = True
        if flop2_all_hands['monster_draw'] and flop1_all_hands['nutted_draw']:
            check_call = True

        # 2.5 + anything
        if flop1_all_hands['made_hand_but_pot_dominated'] and any(flop2_all_hands.values()):
            bet_if_checked_to_me_otherwise_call = True
        if flop2_all_hands['made_hand_but_pot_dominated'] and any(flop1_all_hands.values()):
            bet_if_checked_to_me_otherwise_call = True

        # FOR BOTH CASES BELOW, need to add consideration for if it has been three-bet before me
        # they are not strong enough to continue, unless SPR is very low.
        if bet_if_checked_to_me_otherwise_call:
            if not self.guy_to_right_bet_size:
                action_to_take = 'BET'
            else:
                action_to_take = 'CALL'

        if check_call:
            if not self.guy_to_right_bet_size:
                action_to_take = 'CALL'
            else:
                action_to_take = 'CALL'

        # check folding, as my hand is not strong enough to continue
        if not self.guy_to_right_bet_size and action_to_take == 'FOLD':
            print('everyone checked behind me, so I am checking')
            logger.info('everyone checked behind me, so I am checking')
            return 'CALL', False
        elif self.guy_to_right_bet_size and action_to_take == 'FOLD':
            print('someone bet, my hand is not strong enough to continue')
            logger.info('someone bet, my hand is not strong enough to continue')
            return 'FOLD', False

        return action_to_take, False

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
