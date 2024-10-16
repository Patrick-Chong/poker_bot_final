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

    def turned_top_set_nothing_completed_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR):
        if (AMHOT.turned_top_set_nothing_completed_turn1 and hit_anything_hand_ratings_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and hit_anything_hand_ratings_turn1):
            return 'BET'

        if (AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.did_flush_completed_on_turn2 or AMHOT.did_board_pair_on_turn2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.did_flush_completed_on_turn1 or AMHOT.did_board_pair_on_turn1)):
            # I am in position
            if self.my_position == 6:
                if not guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET'  # FOLD TO A RAISE
            else:
                # add logic here that if last to act bets, SPR >= 4 and I have a flush, trips or underhouse or overpair
                # call, and fold to another bet on the river if I don't improve or hold the nuts on one board.
                # this is a BLUFF CATCHER FOR SURE
                pass

        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.nothing_completed_turn2) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.nothing_completed_turn1):
            if self.my_position == 6:
                if self.guy_to_right_bet_size:
                    return 'BET'  # I think I would get it in- especially if I have overpair on non-completed board
            else:
                if my_SPR >= 4 or my_SPR <= 1:
                    return 'BET' # I think I would get it in- especially if I have overpair on non-completed board

        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1):
            if self.my_position == 6:
                if self.guy_to_right_bet_size:
                   if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET'  # I think fold to a raise because I am getting rolled if I don't have the straight
            else:
                # I think fold if I am OOP, I have better spots
                pass

        if not guy_to_right_bet_size:
            return 'CALL'
        return 'FOLD'


    def turned_nut_house_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR):

        if (AMHOT.turned_nut_house_turn1 and any([hand_ratings_board2_summary['strong_backup_hand'],
                                         hand_ratings_board2_summary['made_hand_but_pot_dominated'],
                                         hand_ratings_board2_summary['stronger_draw'],
                                         hand_ratings_board2_summary['shared_nuts']])) or \
                (AMHOT.turned_nut_house_turn2 and any([hand_ratings_board1_summary['strong_backup_hand'],
                                         hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                         hand_ratings_board1_summary['stronger_draw'],
                                         hand_ratings_board1_summary['shared_nuts']])):
            return 'BET'  # bet get it in

        if (AMHOT.turned_nut_house_turn1 and hand_ratings_board1_summary['weaker_draw']) or \
                (AMHOT.turned_nut_house_turn2 and hand_ratings_board2_summary['weaker_draw']):
            if guy_to_right_bet_size:
                return 'CALL'
            if self.my_position == 6 and not guy_to_right_bet_size:
                return 'BET'
            return 'CALL'  # checking if I am OOP with nut house and weaker draw

        if (AMHOT.turned_nut_house_turn1 and AMHOT.nothing_completed_turn2) or \
                (AMHOT.turned_nut_house_turn2 and AMHOT.nothing_completed_turn1):
            if self.my_position == 6:
                if not guy_to_right_bet_size:
                    return 'BET'
                else:
                    return 'CALL'
            else:
                return 'CALL'  # call a bet OOP, not sure if I should just get it in here

        if (AMHOT.turned_nut_house_turn1 and (AMHOT.did_flush_completed_on_turn2 or AMHOT.did_board_pair_on_turn2)) or \
                (AMHOT.turned_nut_house_turn2 and (AMHOT.did_flush_completed_on_turn1 or AMHOT.did_board_pair_on_turn1)):
            if self.my_position == 6:
                if not guy_to_right_bet_size:
                    return 'BET'  # semi-bluff
                else:
                    return 'CALL'

        if not guy_to_right_bet_size:
            return 'CALL'
        return 'FOLD'

    def board_paired_on_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR):
        # I am in position 
        if no_players_to_act_ahead_of_me == 0:
            if extra_information['checked_on_flop'] or extra_information['i_bet_on_flop']:
                if not guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            (AMHOT.nothing_completed_turn2 or hit_anything_hand_ratings_turn2):
                        return 'BET'

                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            (AMHOT.nothing_completed_turn1 or hit_anything_hand_ratings_turn1):
                        return 'BET'
                else:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_board2_summary['strong_backup_hand'],
                                 hand_ratings_board2_summary['made_hand_but_pot_dominated'],
                                 hand_ratings_board2_summary['stronger_draw'],
                                 hand_ratings_board2_summary['shared_nuts']]):
                        return 'CALL'
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            any([hand_ratings_board1_summary['strong_backup_hand'],
                                 hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                 hand_ratings_board1_summary['stronger_draw'],
                                 hand_ratings_board1_summary['shared_nuts']]):
                        return 'CALL'
        # I am out of position
        else:
            if extra_information['checked_on_flop'] or extra_information['i_bet_on_flop']:
                if not self.guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                        any([hand_ratings_board1_summary['strong_backup_hand'],
                                         hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                         hand_ratings_board1_summary['stronger_draw'],
                                         hand_ratings_board1_summary['shared_nuts']]):
                        return 'BET'

        # mini exploit
        if no_players_to_act_ahead_of_me == 0:
            if extra_information['i_bet_on_flop']:
                if not self.guy_to_right_bet_size:
                    if not any([hand_ratings_board1_summary['strong_backup_hand'],
                                hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                hand_ratings_board1_summary['stronger_draw'],
                                hand_ratings_board1_summary['shared_nuts']]) and \
                        not any([hand_ratings_board2_summary['strong_backup_hand'],
                                 hand_ratings_board2_summary['made_hand_but_pot_dominated'],
                                 hand_ratings_board2_summary['stronger_draw'],
                                 hand_ratings_board2_summary['shared_nuts']]):
                        if my_SPR >= 4:
                            return 'BET'
        if not guy_to_right_bet_size:
            return 'CALL'
        return 'FOLD'

    def flush_completed_on_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                         has_it_been_three_bet):
        # I am in position
        # exploits
        if no_players_to_act_ahead_of_me <= 1:  # if I am last or second last to act
            if extra_information['checked_on_flop'] or extra_information['i_bet_on_flop']:
                if not guy_to_right_bet_size:
                    if AMHOT.did_flush_completed_on_turn1:
                        if not AMHOT.turned_some_flush_turn1 and not any([hand_ratings_board2_summary['strong_backup_hand'],
                                                                          hand_ratings_board2_summary['made_hand_but_pot_dominated'],
                                                                          hand_ratings_board2_summary['stronger_draw'],
                                                                          hand_ratings_board2_summary['shared_nuts']]):
                            if my_SPR >= 4:
                                return 'BET'
                    if AMHOT.did_flush_completed_on_turn2:
                        if not AMHOT.turned_some_flush_turn2 and not any([hand_ratings_board1_summary['strong_backup_hand'],
                                                                          hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                                                          hand_ratings_board1_summary['stronger_draw'],
                                                                          hand_ratings_board1_summary['shared_nuts']]):
                            if my_SPR >= 4:
                                return 'BET'

        # I am out of position
        # TO DO:
        # need to add some code here as 'bluff' catcher, if last to act bets, and i have flush + 2/3 rating on other board
        # ATM no way to tell who bets, will add later, so add this code then

        # I have second nut flush & something decent on other board
        # I am in position
        if no_players_to_act_ahead_of_me == 0:
            if AMHOT.turned_second_nut_flush_turn1 and any([hand_ratings_board2_summary['strong_backup_hand'],
                                                            hand_ratings_board2_summary['made_hand_but_pot_dominated'],
                                                            hand_ratings_board2_summary['stronger_draw'],
                                                            hand_ratings_board2_summary['shared_nuts']]):
                if self.guy_to_right_bet_size:  # FOLD TO A RAISE - need to add if it's a bet or three-bet
                    if my_SPR >= 4:
                        return 'CALL'
                else:
                    return 'BET'
            if AMHOT.turned_second_nut_flush_turn2 and any([hand_ratings_board1_summary['strong_backup_hand'],
                                                            hand_ratings_board1_summary['made_hand_but_pot_dominated'],
                                                            hand_ratings_board1_summary['stronger_draw'],
                                                            hand_ratings_board1_summary['shared_nuts']]):

                if self.guy_to_right_bet_size:  # FOLD TO A RAISE - need to add if it's a bet or three-bet
                    if my_SPR >= 4:
                        return 'CALL'
                else:
                    return 'BET'

        # I am out of position
        else:
            if self.guy_to_right_bet_size:  # FOLD TO A RAISE/ three-bet
                if my_SPR >= 4:
                    return 'CALL'

        if not guy_to_right_bet_size:
            return 'CALL'
        return 'FOLD'



    def analyse_action_on_turn(self, hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                               hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                               AMHOF, AMHOT, my_SPR, no_players_to_act_ahead_of_me, guy_to_right_bet_size):

        # both_hands_turn... COME BACK LATER, MAY BE ABLE TO DELETE IF THEY ARE COVERED IN MY NEW RATING SYSTEM
        # hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw, hand_rating_on_turn1_draw2 = self.both_turn_combination_rating_check(
        #     hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, AMHOF, AMHOT, turn1, turn2, extra_information, my_SPR)

        if hand_ratings_turn1_summary['absolute_nuts'] or hand_ratings_turn2_summary['absolute_nuts']:
            return 'BET'

        # helper, if I hit anything in hand_ratings_board1 or hand_ratings_board2
        hit_anything_hand_ratings_turn1 = True if any([hand.values() for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)][0]) else False
        hit_anything_hand_ratings_turn2 = True if any([hand.values() for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)][0]) else False

        # Treat top set nothing complete separately
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            return self.turned_top_set_nothing_completed_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR)

        # Treat nut house separately (top card paired)
        if AMHOT.turned_nut_house_turn1 or AMHOT.turned_nut_house_turn2:
            return self.turned_nut_house_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR)

        # if board pairs, very binary so treat it separately;
        if AMHOT.did_board_pair_on_turn1 or AMHOT.did_board_pair_on_turn2:
            return self.board_paired_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR)
        # if flush completes, very binary so treat it separately;
        if AMHOT.did_flush_completed_on_turn1 or AMHOT.did_flush_completed_on_turn2:
            return self.flush_completed_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR)

        # OPPONENT WAS AGGRESSOR ON FLOP
        if extra_information['opp_bet_on_flop']:
            # TO DO: need to change this to check if I am OOP or IP to bettor!!
            # for now just check if I have absolute position or not
            # I am OOP
            if self.my_position != 6:
                if not self.guy_to_right_bet_size:
                    # In here if I checked and someone ahead of me bet, or if someone behind me bet
                    # TO DO: add CHECK RAISE HERE; almost always going for the check raise, rather than BET
                    # 100% only check raising here unless SPR is <= 1
                    if hand_ratings_turn1_summary['shared_nuts'] and any([hand_ratings_turn2_summary['strong_backup_hand'],
                                                                          hand_ratings_turn2_summary['made_hand_but_pot_dominated'],
                                                                          hand_ratings_turn2_summary['stronger_draw']]):
                        return 'BET'
                    if hand_ratings_turn2_summary['shared_nuts'] and any([hand_ratings_turn1_summary['strong_backup_hand'],
                                                                          hand_ratings_turn1_summary['made_hand_but_pot_dominated'],
                                                                          hand_ratings_turn1_summary['stronger_draw']]):
                        return 'BET'

                else:
                    # N.B.!!!!
                    # This is the 'weakest' position to be in where you are OOP facing a bet
                    # and you hand doesn't qualify to check raise.
                    # ONLY SCENAIRO I CAN THINK OF TO CONTINUE IS IF I HAVE MASSIVE DRAWS ON BOTH BOARDS.
                    # because anything made is covered in check raising.
                    return 'FOLD'
            # I am IP
            # as per OOP above need to check if I am IP to the bettor on flop
            else:
                if not self.guy_to_right_bet_size:
                    if hand_ratings_turn1_summary['shared_nuts']:
                        if any([hand_ratings_turn2_summary['stronger_draw'],
                                hand_ratings_turn2_summary['made_hand_but_pot_dominated']]):
                            return 'BET'

                        if any([hand_ratings_turn2_summary['strong_backup_hand'],
                                hand_ratings_turn2_summary['weaker_draw']]):
                            return 'CALL'
                    if (hand_ratings_turn1_summary['strong_backup_hand'] and hand_ratings_turn2_summary['stronger_draw']) or \
                        (hand_ratings_turn2_summary['strong_backup_hand'] and hand_ratings_turn1_summary['stronger_draw']):
                            return 'CALL'
                    if hand_ratings_turn1_summary['stronger_draw'] and hand_ratings_turn2_summary['stronger_draw']:
                        return 'CALL'

                else:
                    if hand_ratings_turn1_summary['shared_nuts'] and any([hand_ratings_turn2_summary['stronger_draw'],
                                hand_ratings_turn2_summary['made_hand_but_pot_dominated']]):
                        return 'BET'
                    if (hand_ratings_turn1_summary['shared_nuts'] and hand_ratings_turn2_summary['weaker_draw']) or \
                        (hand_ratings_turn1_summary['strong_backup_hand'] and hand_ratings_turn2_summary['stronger_draw']) or \
                            (hand_ratings_turn1_summary['stronger_draw'] and hand_ratings_turn2_summary['stronger_draw']):
                        return 'CALL'

        # I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR
        if extra_information['i_bet_on_flop'] or extra_information['checked_on_flop']:
            if self.my_position != 6:
                if self.guy_to_right_bet_size:
                    # here I've checked and opp has bet; maybe should always fold if hand not strong enough to CR
                    if hand_ratings_turn1_summary['stronger_draw'] and hand_ratings_turn2_summary['stronger_draw']:
                        return 'CALL'
                else:
                    # TO DO: ADD CHECK-RAISE HERE; you do not want to bet, unless SPR is 1,
                    # All other scenarios you are better off Check-raising
                    if hand_ratings_turn1_summary['shared_nuts'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                    if hand_ratings_turn1_summary['strong_backup_hand'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                    if hand_ratings_turn1_summary['stronger_draw'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                    if hand_ratings_turn1_summary['made_hand_but_pot_dominated'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
            # I am IP
            else:
                if not self.guy_to_right_bet_size:
                    if hand_ratings_turn1_summary['shared_nuts'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                    if hand_ratings_turn1_summary['strong_backup_hand'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                    if hand_ratings_turn1_summary['made_hand_but_pot_dominated'] and hit_anything_hand_ratings_turn2:
                        return 'BET'
                else:
                    if hand_ratings_turn1_summary['shared_nuts'] and any([hand_ratings_turn2_summary['strong_backup_hand'],
                                                                          hand_ratings_turn2_summary['stronger_draw'],
                                                                          hand_ratings_turn2_summary['made_hand_but_pot_dominated']]):
                        return 'BET'
                    if hand_ratings_turn1_summary['shared_nuts'] and hand_ratings_turn2_summary['weaker_draw']:
                        return 'CALL'
                    if hand_ratings_turn1_summary['stronger_draw'] and hand_ratings_turn2_summary['stronger_draw']:
                        return 'CALL'
                    if hand_ratings_turn1_summary['stronger_draw'] and hand_ratings_turn2_summary['strong_backup_hand']:
                        return 'CALL'

        return 'FOLD'

