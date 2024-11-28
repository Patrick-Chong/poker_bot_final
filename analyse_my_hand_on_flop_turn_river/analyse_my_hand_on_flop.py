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

    def has_it_been_three_bet_or_more(self):
        """This won't be perfect because someone could bet small, and someone after that could raise pot.
        So it won't be exactly 3 or 4x pot for example.
        To be safe, I would say that since a 'BET' is 1X the pot. Let's say that 2.5X or more is considered a
        three bet.

        And I've checked that the pot size is how much is in the pot, and does NOT include what people
        have bet in this round of betting.

        OUTSTANDING ISSUE:  as mentioned above, that distinction is quite important, whether someone
        has bet and others have called or soeone has raised a bet.
        Does it make a difference?
        Yes, the difference is that you are calling 1x the pot vs 3 or 4X the pot!!
        If you can differentiate this then there is no difference beyond it."""
        if self.guy_to_right_bet_size >= 2.5*self.pot_size:
            return True
        return False

    def flopped_top_set_no_made_straight_or_flush(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                  my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                  hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                  my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2):
        # I have top set nothing complete on both flops
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return 'BET', True

        # top set + (1 / 1.5 / 2 / 3.5 / 4)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                                                                        hand_ratings_flop2_summary.get('made_nuts_but_vulnerable'),
                                                                        hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                                                                        hand_ratings_flop2_summary.get('monster_draw'),
                                                                        hand_ratings_flop2_summary.get('strong_draw')])) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                                                                      hand_ratings_flop1_summary.get('made_nuts_but_vulnerable'),
                                                                      hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                                                                      hand_ratings_flop1_summary.get('monster_draw'),
                                                                      hand_ratings_flop1_summary.get('strong_draw')])):
                return 'BET', True

        # top set + (3)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('weak_draw')) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('weak_draw')):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # top set + nothing completed on other board
        # I am in position
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    return 'BET', False
            # SHOULD I BET IF NO ONE BET HERE if I am OOP? - I'm not so sure, leave this note here
            # After some thought, I am always at least calling in this spot no matter what.
            return 'CALL', False

        # check folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD'

    def board_paired_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2):

        # if SPR is <= 1, and I have any sort of trips or house (with the exception it wasn't three bet pre_flop and there is an ace on
        # the flop that is paired ; then just get it in regardless.

        # possible non-nutted houses on flop: 1) underhouse, 2) trips, 3) nut house with overhouse avail
        # N.B. reminder: only 'one' house is possible on the flop, no such thing as second or third nut house.
        if no_players_to_act_ahead_of_me == 0:
            if not guy_to_right_bet_size:
                if ((AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or hit_anything_hand_ratings_flop2)) or \
                   ((AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or hit_anything_hand_ratings_flop1)):
                    return 'BET', False  # fold to 3-bet here
            # else:  ## TO DO: WHAT IS THIS SCENARIO?? - check my written notes what it is meant to be
            #     if my_SPR >= 4 or my_SPR <= 1:
            #         return 'BET', False  # fold to 3-bet

        else:
            # if there are others to act ahead of me
            if my_SPR >= 4 or my_SPR <= 1:
                if ((AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                    any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')])) or \
                        ((AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                    any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')])):
                    if guy_to_right_bet_size:
                        return 'CALL', False  # TO DO: fold to 3-bet (e.g. if someone behind you raises or if it was 3-bet before you)

                    else:
                        return 'BET', False  # TO DO: fold to 3-bet or raise behind me or check raise

        # exploit - TO DO: add condition;
        # should exploit if flop is low card paired and cards are far from each other, e.g. 3 3 9
        if no_players_to_act_ahead_of_me == 0:
            if not guy_to_right_bet_size:
                if my_SPR >= 4 or my_SPR <= 1:
                    return 'BET', False  # FOLD to any resistance - it would automatically fold

        # check folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def flush_completed_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2):

        # check, have I covered if I have nut flush? I think so in the main equity rating, but does that get run before this??

        # I have second nut flush and something decent on other board
        if AMHOF.how_nutted_is_my_flush_flop1 == 'second' and any([
            hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
            hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
            hand_ratings_flop2_summary.get('strong_draw'),
            hand_ratings_flop2_summary.get('monster_draw')]) or \
                AMHOF.how_nutted_is_my_flush_flop2 == 'second' and any([
            hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
            hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
            hand_ratings_flop1_summary.get('strong_draw'),
            hand_ratings_flop1_summary.get('monster_draw')]):
            if no_players_to_act_ahead_of_me == 0:
                if guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False  # definitely fold to 3-bet
                else:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False  # fold to 3-bet
            else:
                # fold to any bet OOP, there are much better spots
                # unless last to act is betting, then can bluff catch?
                # but need to functionality to detect last to act betting.
                if not guy_to_right_bet_size:
                    return 'CALL', False

        # exploit
        if (AMHOF.is_flush_completed_on_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')])) or \
            (AMHOF.is_flush_completed_on_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                     hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_flop1_summary.get('strong_draw'),
                     hand_ratings_flop1_summary.get('monster_draw')])):
            if no_players_to_act_ahead_of_me <= 0:
                if not guy_to_right_bet_size:
                    if my_SPR >= 4:
                        return 'BET', False  # fold to any resistance

            else:
                # TO DO: if last to act bets, and I have flush and something decent on other board, call to see what happens on turn
                # typically if they don't have it, they will check the turn
                # Need functionality to detect if last to act bets, so add this later
                if not guy_to_right_bet_size:
                    return 'CALL', False

        # check folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def flopped_nut_house(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2):

        if AMHOF.nut_house_on_flop1 and AMHOF.nut_house_on_flop2:
            return 'BET', True

        if AMHOF.nut_house_on_flop1 and any([
                         hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')]) or \
            AMHOF.nut_house_on_flop2 and any([
                         hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')]):
            return 'BET', True  # bet get it in

        if (AMHOF.nut_house_on_flop1 and hand_ratings_flop2_summary.get('weak_draw')) or \
            (AMHOF.nut_house_on_flop2 and hand_ratings_flop1_summary.get('weak_draw')):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    return 'CALL', False  # FOLD to three-bet
            else:
                # TO ADD: FOLD to three-bet
                return 'CALL', False  # FOLD to three-bet

        # I have nothing rated on other board, and other board not completed
        if AMHOF.nut_house_on_flop1 and not hit_anything_hand_ratings_flop2:
            if AMHOF.nothing_completed_flop2:
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
                else:
                    return 'CALL', False  # I think I would call a 3-bet even but ideally not get it in yet
            else:
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False  # TO DO: ADD fold to three-bet as I have nothing on completed board
                    else:
                        return 'CALL', False  # sticky situation I have nuts on one board but other comlete and I have nothing, still call and see turn
                else:
                    return 'CALL', False  # FOLD to 3 bet.

        if AMHOF.nut_house_on_flop2 and not hit_anything_hand_ratings_flop1:
            if AMHOF.nothing_completed_flop1:
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
                else:
                    return 'CALL', False  # I think I would call a 3-bet even but ideally not get it in yet
            else:
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False  # TO DO: ADD fold to three-bet as I have nothing on completed board
                    else:
                        return 'CALL', False  # sticky situation I have nuts on one board but other comlete and I have nothing, still call and see turn
                else:
                    return 'CALL', False

        # check folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def analyse_action_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                               my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                               hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                               my_SPR, extra_information):
        """
        Options here:
        - hand_ratings_flop1_made;
            - 'made_hand_wont_change'
            - 'made_hand_unlikely_to_change'
            - 'made_nuts_but_vulnerable'
            - 'made_hand_but_pot_dominated'
        - hand_ratings_flop1_draw;
            - 'monster_draw'
            - 'weak_draw'
            - 'strong_draw'


        If the decision is to BET and get it all in if possible, you want to return True as second
        argument - it represents 'check_raise_hand_condition' met.
        """

        # TO DO: If my SPR is <= 1 on the flop, then pot and go all in regardless, too shallow to do anything else
        # need to be careful, if it is multiway the pot could be quite big relative to your stack, so maybe only
        # if it is heads up go in regardless
        # breakpoint()
        # 0.5
        # N.B. Second argument returned is whether to check-raise; default all to False for now
        if my_hand_rating_made_on_flop1.get('made_hand_wont_change') or my_hand_rating_made_on_flop2.get('made_hand_wont_change'):
            return 'BET', True

        # helper, if I hit anything in hand_ratings_board1 or hand_ratings_board2
        hit_anything_hand_ratings_flop1 = True if any([hand_ratings_flop1_summary[val] for val in hand_ratings_flop1_summary]) else False
        hit_anything_hand_ratings_flop2 = True if any([hand_ratings_flop1_summary[val] for val in hand_ratings_flop2_summary]) else False

        # Treat top set nothing completed separately
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return self.flopped_top_set_no_made_straight_or_flush(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                           my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                           hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                           AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                           my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2)

        # Treat board pairing separately
        if AMHOF.is_board_paired_on_flop1 or AMHOF.is_board_paired_on_flop2:
            return self.board_paired_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2)

        # Treat flush completing separately
        if AMHOF.is_flush_completed_on_flop1 or AMHOF.is_flush_completed_on_flop2:
            return self.flush_completed_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2)

        # Treat nut house separately
        if AMHOF.nut_house_on_flop1 or AMHOF.nut_house_on_flop2:
            return self.flopped_nut_house(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, hit_anything_hand_ratings_flop1, hit_anything_hand_ratings_flop2)

        # MAIN STRATEGY
        # 1 + anything (except 3, then call a BET or BET if checked to me)
        if my_hand_rating_made_on_flop1.get('made_hand_unlikely_to_change') and any([my_hand_rating_made_on_flop2.get('made_nuts_but_vulnerable'),
                                                                                 my_hand_rating_made_on_flop2.get('made_hand_but_pot_dominated'),
                                                                                 my_hand_rating_made_on_flop2.get('monster_draw')]):
            return 'BET', True
        if my_hand_rating_made_on_flop2.get('made_hand_unlikely_to_change') and any([my_hand_rating_made_on_flop1.get('made_nuts_but_vulnerable'),
                                                                                 my_hand_rating_made_on_flop1.get('made_hand_but_pot_dominated'),
                                                                                 my_hand_rating_made_on_flop1.get('monster_draw')]):
            return 'BET', True
        if (my_hand_rating_made_on_flop1.get('made_hand_unlikely_to_change') and my_hand_rating_made_on_flop2.get('weak_draw')) or \
                (my_hand_rating_made_on_flop2.get('made_hand_unlikely_to_change') and my_hand_rating_made_on_flop1.get('weak_draw')):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # 1.5 + 1.5
        if my_hand_rating_made_on_flop1.get('made_nuts_but_vulnerable') and my_hand_rating_made_on_flop2.get('made_nuts_but_vulnerable'):
            return 'BET', True
        # breakpoint()
        # 2 + (2 / 3.5 / 4) or 1.5 + (2 / 3.5 / 4)
        if (my_hand_rating_made_on_flop1.get('made_hand_but_pot_dominated') or my_hand_rating_made_on_flop1.get('made_nuts_but_vulnerable')) and \
                any([my_hand_rating_made_on_flop2.get('made_hand_but_pot_dominated'),
                     my_hand_rating_made_on_flop2.get('strong_draw'),
                     my_hand_rating_made_on_flop2.get('monster_draw')]):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False
                else:  # TO DO: Add fold to 3-bet here
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False
            else:
                if not self.guy_to_right_bet_size:
                    return 'CALL', False  # checking, OOP you do not want to BET if you have unsure hand
                else:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False
                    else:
                        return 'FOLD', False
        if (my_hand_rating_made_on_flop2.get('made_hand_but_pot_dominated') or my_hand_rating_made_on_flop2.get('made_nuts_but_vulnerable')) and \
                any([my_hand_rating_made_on_flop1.get('made_hand_but_pot_dominated'),
                     my_hand_rating_made_on_flop1.get('strong_draw'),
                     my_hand_rating_made_on_flop1.get('monster_draw')]):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False
                else:  # TO DO: Add fold to 3-bet here
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False
                    else:
                        return 'FOLD', False
            else:
                if not self.guy_to_right_bet_size:
                    return 'CALL', False  # checking, OOP you do not want to BET if you have unsure hand
                else:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False

        # 3.5 + 4
        if (my_hand_rating_made_on_flop1.get('strong_draw') and my_hand_rating_made_on_flop2.get('monster_draw') or
                my_hand_rating_made_on_flop2.get('strong_draw') and my_hand_rating_made_on_flop1.get('monster_draw')):
            # I am calling a bet or checking if I am last to act
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False
                    else:
                        # TO DO: ADD FOLD TO THREE BET
                        return 'CALL', False
                else:
                    # TO DO: ADD FOLD TO THREE BET
                    return 'CALL', False
            else:
                if not self.guy_to_right_bet_size:
                    # CHECKING, don't get too aggro with a draw
                    return 'CALL', False
                else:
                    # TO DO: ADD FOLD TO THREE BET
                    return 'CALL', False

        # 4 + 4
        if my_hand_rating_made_on_flop1.get('monster_draw') and my_hand_rating_made_on_flop2.get('monster_draw'):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False  # even three bets I would call and go with, with two monster draws

        # check folding, as my hand is not strong enough to continue
        if not self.guy_to_right_bet_size:
            print('everyone checked behind me, so I am checking')
            logger.info('everyone checked behind me, so I am checking')
            return 'CALL', False
        else:
            print('someone bet, my hand is not strong enough to continue')
            logger.info('someone bet, my hand is not strong enough to continue')
            return 'FOLD', False

    #     Reminder for CHECK-RAISING:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
