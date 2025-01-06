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

    def turned_top_set_nothing_completed_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                my_SPR_before_any_betting, no_players_in_pot):

        # Continuation from bot_run8 scenario2_on_flop, scenario2_turn_continued_aggression_from_flop_with_second_nuts_and_nuts
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_second_nut_straight_turn2 and AMHOF.flopped_second_nut_straight_flop2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turned_second_nut_straight_turn1 and AMHOF.flopped_second_nut_straight_flop1):
            if extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    return 'CALL', False


        # top set one turn and something rated on other
        if (AMHOT.turned_top_set_nothing_completed_turn1 and hit_anything_hand_ratings_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and hit_anything_hand_ratings_turn1):
            return 'BET', True

        # top set one turn other turn flush or board pair - this is handled in other function for board pair
        # or flush completed.
        # I AM SEMI BLUFFING**
        if (AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.did_flush_completed_on_turn2 or AMHOT.did_board_pair_on_turn2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.did_flush_completed_on_turn1 or AMHOT.did_board_pair_on_turn1)):
            # I am in position
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    if my_SPR >= 4:
                        return 'BET', False  # FOLD TO A RAISE
            if no_players_in_pot <= 3:
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        if no_players_to_act_ahead_of_me <= 1:
                            if my_SPR >= 4:
                                return 'BET', False  # FOLD TO A RAISE

        # top set one turn and nothing completed on other turn
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.nothing_completed_turn2) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.nothing_completed_turn1):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    return 'BET', False  # I think I would get it in- especially if I have overpair on non-completed board
            # else:
                # if I am not last to act then just check, since i have nothing on other board.
                # lets stick with playing tight to begin.
            if no_players_in_pot <= 3:
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        if no_players_to_act_ahead_of_me <= 1:
                            if my_SPR >= 4:
                                return 'BET', False  # FOLD TO A RAISE

        # top set one turn, straight completed on other
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                   if my_SPR >= 4:
                        return 'BET', False  # I think fold to a raise because I am getting rolled if I don't have the straight
            # else:
            #     # I think fold if I am OOP, I have better spots
            #     pass
            if no_players_in_pot <= 3:
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        if no_players_to_act_ahead_of_me <= 1:
                            if my_SPR >= 4:
                                return 'BET', False  # FOLD TO A RAISE

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def turned_nut_house_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet):

        if my_SPR_before_any_betting <= 1:
            return 'BET', True

        # I have nut house one turn and something rated on other
        if (AMHOT.turned_nut_house_turn1 and any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                                 hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                                                 hand_ratings_board2_summary.get('stronger_draw'),
                                                 hand_ratings_board2_summary.get('shared_nuts')])) or \
                (AMHOT.turned_nut_house_turn2 and any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                         hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                                         hand_ratings_board1_summary.get('stronger_draw'),
                                         hand_ratings_board1_summary.get('shared_nuts')])):
            return 'BET', True  # bet get it in

        # I have nut house one turn and weak draw on other
        if (AMHOT.turned_nut_house_turn1 and hand_ratings_board2_summary.get('weaker_draw')) or \
                (AMHOT.turned_nut_house_turn2 and hand_ratings_board1_summary.get('weaker_draw')):
            # Ideally I don't want to get it in with someone, but I do want to bet once since no one might have it
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False  # I think I would get it in

        # I have nut house one board and other board is completed (but I don't have anything, or would be rated above)
        if (AMHOT.turned_nut_house_turn1 and AMHOT.nothing_completed_turn2) or \
                (AMHOT.turned_nut_house_turn2 and AMHOT.nothing_completed_turn1):
            # Here be careful, I would fold to three-bet, what are ppl three-betting?? only the nuts
            if has_it_been_three_bet:
                if my_SPR_before_any_betting > 4:
                    return 'FOLD', False
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        #  I have nut house one turn and other turn board is paired or flush completed or straight completed
        if (AMHOT.turned_nut_house_turn1 and (AMHOT.did_flush_completed_on_turn2 or AMHOT.did_board_pair_on_turn2 or AMHOT.did_straight_complete_on_turn2)) or \
                (AMHOT.turned_nut_house_turn2 and (AMHOT.did_flush_completed_on_turn1 or AMHOT.did_board_pair_on_turn1 or AMHOT.did_straight_complete_on_turn1)):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False  # semi-bluff
                else:
                    return 'CALL', False  # call and see if I still have nuts on river
            if extra_information.get('checked_on_flop') or extra_information('i_bet_on_flop'):
                # if checked on flop and I hit nut house on turn and other complete, worth one bet.
                if not guy_to_right_bet_size:
                    return 'BET', False
            if has_it_been_three_bet:
                if my_SPR_before_any_betting <= 4:  # SPR is too shallow to fold.
                    return 'CALL', False

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def board_paired_on_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet):
        """
        Note the best hand I have in this function is mediocre like trips, underhouse, second/third nut house.
        If I had any of the other, it is dealt with before this function, e.g. nut house, or quads, etc.
        """
        # in other locked functions, I have a condition that if SPR <= 1 then just get it it in.
        # in this case I don't think I would do it, if I hit trips for example, have nothing on
        # other turn and the opp bet on the flop. I could be dead.
        # THE EXCEPTION is if I hit trips and top card paired
        # Keep in mind, this function is for any houses that is not the nuts and not strong.

        # I am in position
        if no_players_to_act_ahead_of_me == 0:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            (AMHOT.nothing_completed_turn2 or hit_anything_hand_ratings_turn2):
                        return 'BET', False

                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            (AMHOT.nothing_completed_turn1 or hit_anything_hand_ratings_turn1):
                        return 'BET', False
                else:
                    # IF SOMEONE BETS AND ONE BOARD IS PAIRED YOU KNOW THEY LIKELY HAVE SOMETHING ON THAT BOARD.
                    # SO BE CAREFUL, YOU ARE BLUFF CATCHING MOST OF THE TIME! (then again if it was checked on flop maybe not)
                    # YOU WANT TO MOSTLY PLAY NUTTED HANDS THAT DOMINATES OPP WHEN BOARD PAIRED OR BE THE AGGRESSOR
                    # JUST BE CAREFUL AND PLAY STRONG HANDS IN THIS POSITION
                    # I removed 'stronger_draw' from below next 3 batches, remove it from my physical notes too
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                 hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_board2_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1:  # SPR too low to fold regardless of action
                            return 'CALL', False
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        return 'CALL', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                 hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_board1_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1:  # SPR too low to fold regardless of action
                            return 'CALL', False
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        return 'CALL', False
        # I am out of position
        else:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not self.guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                        any([hand_ratings_board2_summary.get('strong_backup_hand'),
                             hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                             hand_ratings_board2_summary.get('shared_nuts')]):
                        return 'BET', False

                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                        any([hand_ratings_board1_summary.get('strong_backup_hand'),
                             hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                             hand_ratings_board1_summary.get('shared_nuts')]):
                        return 'BET', False
                else:
                    # this is very weak, but if SPR is <= 1.5 and checked on the flop or I was aggressor just get it in
                    # SPR is too low to do anything else.
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    if my_SPR_before_any_betting <= 1.5:
                        # Otherwise, call a bet and see what happens on river
                        if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                 hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_board2_summary.get('shared_nuts')]):
                            return 'CALL', False
                        if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                 hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_board1_summary.get('shared_nuts')]):
                            return 'CALL', False

        # mini exploit - I don't have anything on paired board but something on other board
        if not any([hand_ratings_board1_summary.get('strong_backup_hand'),
                    hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                    hand_ratings_board1_summary.get('stronger_draw'),
                    hand_ratings_board1_summary.get('shared_nuts')]) or \
                any([hand_ratings_board2_summary.get('strong_backup_hand'),
                     hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_board2_summary.get('stronger_draw'),
                     hand_ratings_board2_summary.get('shared_nuts')]):
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if no_players_to_act_ahead_of_me == 0:
                    if not self.guy_to_right_bet_size:
                        if my_SPR >= 4:
                            return 'BET', False
                # Special condition where <= 3 players in pot
                if no_players_in_pot <= 3:
                    if not self.guy_to_right_bet_size:
                        return 'BET', False

        # Check folding, my hand is not strong enough
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def flush_completed_on_turn_play(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                     hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_board1_summary, hand_ratings_board2_summary,
                                     hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                     my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet):
        """
        In this function my best hand is mediocre/exploit, i.e. it won't be the nuts.
        Because nut flush and anything strong would have been dealt before this function.
        So if I have second nuts, or if it is 3-handed or less, I will exploit in certain spots.
        """
        # I am in position
        # exploits
        if no_players_in_pot <= 3:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    if AMHOT.did_flush_completed_on_turn1:
                        if any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                                hand_ratings_board2_summary.get('stronger_draw'),
                                hand_ratings_board2_summary.get('shared_nuts')]):
                            if my_SPR >= 4:
                                return 'BET', False
                    if AMHOT.did_flush_completed_on_turn2:
                        if any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                                hand_ratings_board1_summary.get('stronger_draw'),
                                hand_ratings_board1_summary.get('shared_nuts')]):
                            if my_SPR >= 4:
                                return 'BET', False

        # I am out of position
        # TO DO (maybe add later, play straight forward nuts for now):
        # need to add some code here as 'bluff' catcher, if last to act bets, and i have flush + 2/3 rating on other board
        # ATM no way to tell who bets, will add later, so add this code then
        # leave this for now, just play nutted hands.

        # I have second nut flush & something decent on other board
        if no_players_to_act_ahead_of_me == 0 or no_players_in_pot <= 3:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if AMHOT.turned_second_nut_flush_turn1 and any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                                                hand_ratings_board2_summary.get('made_hand_but_pot_dominated'),
                                                                hand_ratings_board2_summary.get('stronger_draw'),
                                                                hand_ratings_board2_summary.get('shared_nuts')]):
                    if self.guy_to_right_bet_size:  # FOLD TO A RAISE - DONE
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        else:
                            if my_SPR >= 4:
                                return 'CALL', False
                    else:
                        return 'BET', False
                if AMHOT.turned_second_nut_flush_turn2 and any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                                                hand_ratings_board1_summary.get('made_hand_but_pot_dominated'),
                                                                hand_ratings_board1_summary.get('stronger_draw'),
                                                                hand_ratings_board1_summary.get('shared_nuts')]):

                    if self.guy_to_right_bet_size:  # FOLD TO A RAISE - DONE
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        else:
                            if my_SPR >= 4:
                                return 'CALL', False
                    else:
                        return 'BET', False

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def analyse_action_on_turn(self, hand_rating_on_turn1_made, hand_rating_on_turn2_made, hand_rating_on_turn1_draw,
                               hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                               AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor):
        """
        1) absolute nuts:
            - nut flush
            - quads
            - overhouse
            - straight flush

        2) shared nuts:
            - nut straight, made on flop and turn
        3) strong backup hand:
            - set
            - two pair with top pair
        4) stronger draws:
            - nut flush + any wrap
            - nut flush + top two pair or any set
            - any flush + open-ended straight or wrap
            - nut flush draw + set, on a straight complete board
            - two different nut flush draws on one board
        5) weaker draws:
            - any wrap on rainbow or non-rainbow turn
            - any straight on rainbow or non-rainbow turn
            - set on a turn with flush or straight complete
            - overpair to the board
            - any two pair
        6) made hand potentially dominated:
            - Non-nut straight made on flop or turn
        """
        if hand_ratings_turn1_summary.get('absolute_nuts') or hand_ratings_turn2_summary.get('absolute_nuts'):
            return 'BET', True

        # If I have a straight, i.e. shared nuts on either turns, run shared_nuts logic below these 'special cases'
        if not hand_ratings_turn1_summary.get('shared_nuts') and not hand_ratings_turn2_summary.get('shared_nuts'):
            # helper, if I hit anything in hand_ratings_board1 or hand_ratings_board2
            hit_anything_hand_ratings_turn1 = True if any([hand for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)]) else False
            hit_anything_hand_ratings_turn2 = True if any([hand for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)]) else False
            # Treat top set nothing complete separately
            if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
                return self.turned_top_set_nothing_completed_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                                                     hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                                     hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                                     my_SPR_before_any_betting, no_players_in_pot)

            # Treat nut house separately (top card paired)
            if AMHOT.turned_nut_house_turn1 or AMHOT.turned_nut_house_turn2:
                return self.turned_nut_house_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                                       hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                       hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot,
                                                       has_it_been_three_bet)

            # if board pairs, very binary so treat it separately;
            if AMHOT.did_board_pair_on_turn1 or AMHOT.did_board_pair_on_turn2:
                return self.board_paired_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                             hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                             hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet)
            # if flush completes, very binary so treat it separately;
            if AMHOT.did_flush_completed_on_turn1 or AMHOT.did_flush_completed_on_turn2:
                return self.flush_completed_on_turn_play(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_rating_on_turn1_made, hand_rating_on_turn2_made,
                                                         hand_rating_on_turn1_draw, hand_rating_on_turn2_draw, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                         hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOT, my_SPR,
                                                         my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet)


        # Below are cases mostly when I have nut straight, i.e. shared_nuts
        if hand_ratings_turn1_summary.get('shared_nuts') and hand_ratings_turn2_summary.get('shared_nuts'):
            return 'BET', True

        # two helpers to be used further down below
        straight_completed_on_flop1 = True if AMHOF.is_straight_completed_on_flop1 else False
        straight_completed_on_flop2 = True if AMHOF.is_straight_completed_on_flop2 else False

        # OPPONENT WAS AGGRESSOR ON FLOP
        if extra_information.get('opp_bet_on_flop'):
            # SPLIT OUT INTO <= 3 players vs. the rest (full-ring)
            # shared nuts (nut straight) MADE ON TURN, and not made on flop
            if ((hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1) and
                any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                     hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_turn2_summary.get('stronger_draw')])) or \
                ((hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2) and
                any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                     hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_turn1_summary.get('stronger_draw')])):
                # <= 3 players
                if no_players_in_pot <= 3:
                    # I am in position to aggressor
                    if am_i_in_position_to_bettor:
                        # i.e. opp bet on flop but checked on the turn
                        if not guy_to_right_bet_size:
                            return 'BET', True
                        else:
                            return 'CALL', False
                    else:
                        if guy_to_right_bet_size:
                            # opp bet on flop when no straight completed then bet on turn when straight completed
                            # and I have the nut straight, highly likely he doesn't have nut straight, so check raising,
                            # since I have something decent on other board too.
                            if not straight_completed_on_flop1 and hand_ratings_turn1_summary.get('shared_nuts'):
                                return 'BET', True
                            if not straight_completed_on_flop2 and hand_ratings_turn2_summary.get('shared_nuts'):
                                return 'BET', True
                        else:
                            # Check raising, or will check-raise in the call/raise/bet function in app.py handle it?
                            if not straight_completed_on_flop1 and hand_ratings_turn1_summary.get('shared_nuts'):
                                return 'BET', True
                # full ring play - be tighter
                else:
                    if am_i_in_position_to_bettor:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            # even against 3-bet I think I would call with this strong hand, but can change later if not
                            return 'CALL', False
                    else:
                        if guy_to_right_bet_size:
                            # check raising mostly, but this could be someone behind me betting,
                            # I still think get in, as my hand is strong
                            return 'BET', False

            # similar nut straight MADE ON TURN with weaker draw, I write it out separately to the above
            # since it's not as strong and I would play it differently.
            if (hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1 and hand_ratings_turn2_summary.get('weaker_draw')) or \
                    (hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2 and hand_ratings_turn1_summary.get('weaker_draw')):

                # below I would play it the same for full-ring vs 3 players except for the spot where I differentiate
                if am_i_in_position_to_bettor:
                    if not guy_to_right_bet_size:
                        if no_players_in_pot <= 3:
                            return 'BET', False
                        else:
                            if no_players_to_act_ahead_of_me == 0:
                                return 'BET', False
                            else:
                                return 'CALL', False
                    else:
                        # straight made and opp bet on flop and turn, see what happens on river
                        if not has_it_been_three_bet:
                            if no_players_in_pot <= 3:
                                # likely I am beat, but since in position call and see what happens, and since 3-handed play
                                return 'CALL', False
                            else:
                                return 'FOLD', False  # not sure about this one, if I am in position to bettor I think call
                                                      # but I need to collect that piece of information, for now just fold
                        else:
                            # not sure yet, but I think fold if it's been 3-bet at least one of them will have nut straight
                            return 'FOLD', False
                else:
                    if no_players_in_pot <= 3:
                        if guy_to_right_bet_size:
                            return 'CALL', False  # hand not strong enough to check-raise
                        else:
                            return 'CALL', False  # just check and get to show down
                    else:
                        if no_players_to_act_ahead_of_me == 0:
                            if not guy_to_right_bet_size:
                                return 'BET', False
                        return 'CALL', False

            # shared nuts (nut straight) MADE ON FLOP, and still have nut straight on the turn
            # I have considered 3 players vs. full-ring I would play mostly the same except where I've specified.
            if hand_ratings_turn1_summary.get('shared_nuts') and straight_completed_on_flop1:
                if (hand_ratings_turn2_summary.get('made_hand_but_pot_dominated') or
                        hand_ratings_turn2_summary.get('strong_backup_hand')):
                    if am_i_in_position_to_bettor:
                        if not guy_to_right_bet_size:  # means opp bet on flop but checked on turn when straight go there
                            return 'BET', True
                        else:
                            if has_it_been_three_bet:
                                # TO DO: come back, not sure what to do, 3-bet/get it in? both hands are quite strong
                                return 'BET', True
                            else:
                                return 'BET', True  # raising here my hand is strong, nut straight with something strong made
                    else:
                        # Plan to check raise
                        return 'BET', True
                if hand_ratings_turn2_summary.get('stronger_draw'):
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        if has_it_been_three_bet or guy_to_right_bet_size:  # could get it in but since one hand is still draw see what river brings
                            return 'CALL', False
                    else:
                        if not guy_to_right_bet_size:
                            if am_i_in_position_to_bettor:
                                return 'BET', False  # charge opp if he is drawing to house
                            else:
                                return 'CALL', False  # take a free card, since I am OOP and one hand is still draw and to disguise my nut straight
                        else:
                            # I would call with 3 players or full-ring, even if 3-bet
                            return 'CALL', False

                if hand_ratings_turn2_summary.get('weaker_draw'):
                    if has_it_been_three_bet:
                        if my_SPR_before_any_betting > 1.5:
                            return 'FOLD', False
                    if guy_to_right_bet_size:
                        return 'CALL', False
                    else:
                        if no_players_to_act_ahead_of_me == 0:  # take free card? instead of betting?
                            if (hand_ratings_turn1_summary.get('shared_nuts') and hand_ratings_turn2_summary.get('weaker_draw')) or \
                                    (hand_ratings_turn2_summary.get('shared_nuts') and hand_ratings_turn1_summary.get('weaker_draw')):
                                if am_i_in_position_to_bettor:
                                    return 'BET', False
                                else:
                                    return 'BET', False  # check raise, likely opp doesn't have the nut straight as he bet on flop
                                    # but my backup hand is weak, I think check for deception, then can get more value
                                    # on flop as opp doesn't expect us to have nuts if it remains nuts on river           return 'BET', False
            # Same as above but switch turns around
            if hand_ratings_turn2_summary.get('shared_nuts') and straight_completed_on_flop2:
                if (hand_ratings_turn1_summary.get('made_hand_but_pot_dominated') or
                        hand_ratings_turn1_summary.get('strong_backup_hand')):
                    if am_i_in_position_to_bettor:
                        if not guy_to_right_bet_size:
                            return 'BET', True
                        else:
                            if has_it_been_three_bet:
                                # come back, not sure what to do, get it in?
                                return 'CALL', False
                            else:
                                return 'CALL', False
                    else:
                        # Plan to check raise
                        return 'BET', True
                if hand_ratings_turn1_summary.get('stronger_draw'):
                    if guy_to_right_bet_size:
                        return 'CALL', False
                    else:
                        if no_players_to_act_ahead_of_me == 0:
                            return 'BET', False
                        else:
                            # I think better take a free card then bet
                            return 'CALL', False

                if hand_ratings_turn1_summary.get('weaker_draw'):
                    if has_it_been_three_bet:
                        if my_SPR_before_any_betting > 1.5:
                            return 'FOLD', False
                        else:
                            return 'BET', False
                    if guy_to_right_bet_size:
                        return 'CALL', False
                    else:
                        if no_players_to_act_ahead_of_me == 0:
                            return 'BET', False

            # strong but not nutted made hand + strong draw
            # TO DO: Again, I need to see if I am in position of person betting, if not I may strongly consider folding, but
            # just call for now as long as it has not been 3-bet.
            if (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                    (hand_ratings_turn2_summary.get('strong_backup_hand') and hand_ratings_turn1_summary.get('stronger_draw')) or \
                    (hand_ratings_turn1_summary.get('stronger_draw') and hand_ratings_turn2_summary.get('stronger_draw')):

                # I am IP, <= 3 players
                if no_players_in_pot <= 3:
                    if guy_to_right_bet_size:
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        if my_SPR_before_any_betting >= 4:
                            # FOLD DRAWS? IF SO FOLD THIS, or split out the double draw and treat it separately, as one hand is made
                            return 'CALL', False
                    # If checked to me on turn, after opp was aggressor on flop, be careful
                    # nothing completed so opp may be trapping with a monster
                    else:
                        # play it passively, my hands aren't made and could be dominated, opp could be trapping,
                        # better to take a free card. And get to showdown.
                        if am_i_in_position_to_bettor:
                            return 'CALL', False
                        else:
                            return 'CALL', False

                # FULL RING PLAY for the above
                # Definitely want to play passively, since someone bet on flop, and nothing really completed
                # hope is I get to showdown with what I have or hit the nuts with my stronger draw on the river
                else:
                    if guy_to_right_bet_size:
                        if has_it_been_three_bet:
                            # there are better spots
                            return 'FOLD', False
                        if my_SPR_before_any_betting >= 3:
                            return 'CALL', False
                    else:
                        return 'CALL', False  # as per note above don't want to get loads in with this hand, play passively and see river card.


            # SEMI-bluff where I have nut straight on one board that was made on the TURN, but nothing on other;
            # if 3-handed in any position I would call a bet fold to three bet. And bet if last to act in position.
            # in full ring play if last to act and checked to me I would bet and fold to three-bet.
            if hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1:
                if no_players_in_pot <= 3:
                    if no_players_to_act_ahead_of_me <= 1:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                    if guy_to_right_bet_size and not has_it_been_three_bet:  # bluff catcher
                        return 'CALL', False
                # FULL RING PLAY
                else:
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False


        # I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            # See test_bot_run2_turn.py / test_bot_run_scenario1
            if (hand_ratings_turn1_summary.get('shared_nuts') and AMHOF.flopped_any_flush_flop2) or \
                (hand_ratings_turn2_summary.get('shared_nuts') and AMHOF.flopped_any_flush_flop1):
                if no_players_to_act_ahead_of_me <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if has_it_been_three_bet:
                            return 'FOLD', False  # not sure about this one but you might be getting rolled if you call, so fold
                        else:
                            return 'CALL', False
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

            # shared nuts (nut straight) MADE ON TURN + strong made hand or strong draw
            # TO DO LATER: maybe split out the stronger_draw, as I would play more passively since not made hand
            if ((hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1) and
                any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                     hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_turn2_summary.get('stronger_draw')])) or \
                    ((hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2) and
                     any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                          hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                          hand_ratings_turn1_summary.get('stronger_draw')])):

                if no_players_in_pot <= 3:
                    if has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        return 'BET', True  # I think I would get it in whether someone bets or checks to me, my hand is strong enough.
                                            # especially given the passiveness of opp on flop
                # FULL ring play
                else:
                    # I have considered 3-bet below and I would play it the same as someone betting, since my hand
                    # is very strong, or rather since my hand beats a lot of other hands.
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            return 'CALL', False  # hand too strong to fold I think
                    else:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            return 'CALL', False

            # shared nuts (nut straight) MADE ON TURN + weak draw
            if ((hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1) and
                hand_ratings_turn2_summary.get('weaker_draw')) or \
                ((hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2) and
                 hand_ratings_turn1_summary.get('weaker_draw')):
                if no_players_in_pot <= 3:
                    if no_players_to_act_ahead_of_me <= 1:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            return 'CALL', False
                    else:
                        if has_it_been_three_bet:
                            return 'FOLD', False  # what are people three-betting? only nut nut, or nut + something better than weaker draw
                        else:
                            return 'CALL', False  # check for disguise given I am OOP

                # FULL ring play
                else:
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if has_it_been_three_bet:
                                if my_SPR_before_any_betting < 1:
                                    return 'CALL', False
                                else:
                                    return 'FOLD', False  # definitely someone has a better hand than me
                            else:
                                return 'CALL', False
                    else:
                        if not guy_to_right_bet_size:
                            return 'CALL', False  # I am OOP, best to play passively given my other hand is weaker
                        else:
                            return 'CALL', False

            # strong but not nutted made hand + strong draw
            # TO DO: Again, I need to see if I am in position of person betting, if not I may strongly consider folding, but
            # just call for now as long as it has not been 3-bet.
            if (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                (hand_ratings_turn2_summary.get('strong_backup_hand') and hand_ratings_turn1_summary.get('stronger_draw')):
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # FOLD to 3-bet? I'm not sure given the passiveness on the flop by opp
                        if has_it_been_three_bet:
                            if my_SPR_before_any_betting <= 1:
                                return 'CALL', False
                            else:
                                return 'FOLD', False
                        return 'CALL', False
                # full-ring play
                else:
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if has_it_been_three_bet:
                                return 'FOLD', False  # likely someone has nuts
                            else:
                                return 'CALL', False
                    else:
                        # since my hand is not nutted but strong, play passively OOP
                        if guy_to_right_bet_size:
                            if not has_it_been_three_bet:
                                return 'CALL', False
                            else:
                                if my_SPR_before_any_betting <= 1:
                                    return 'CALL', False
                                else:
                                    return 'FOLD', False
                        else:
                            return 'CALL', False

            # stronger draw both hands
            # I have considered full ring vs. 3 players, play passively and I would do the same
            if hand_ratings_turn1_summary.get('stronger_draw') and hand_ratings_turn2_summary.get('stronger_draw'):
                if guy_to_right_bet_size:
                    if has_it_been_three_bet:
                        if my_SPR_before_any_betting <= 1:
                            return 'CALL', False
                        return 'FOLD', False
                    else:
                        if my_SPR_before_any_betting >= 2:  # need some implied odds to continue; 2 if perfect, think about it
                            return 'CALL', False
                else:
                    return 'CALL', False


            # SEMI-bluff where I have nut straight on one board that was made on the turn, but nothing on other;
            # if 3-handed in any position I would call a bet fold to three bet. And bet if last to act in position.
            # in full ring play if last to act and checked to me I would bet and fold to three-bet.
            if ((hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1) or
                    (hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2)):
                if no_players_in_pot <= 3:
                    if no_players_to_act_ahead_of_me <= 1:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                    if guy_to_right_bet_size:
                        if has_it_been_three_bet:
                            if my_SPR_before_any_betting <= 1:
                                return 'CALL', False
                            else:
                                return 'FOLD', False
                        return 'CALL', False  # bluff catcher
                # FULL RING PLAY
                else:
                    if no_players_to_act_ahead_of_me == 0:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # From both_hands_turn...
        if not guy_to_right_bet_size:
            if no_players_to_act_ahead_of_me == 0 or (no_players_in_pot <= 3):
                if AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 or AMHOT.AKQJ10_nut_straight_in_my_hand_turn2:
                    # If I had something on other hand, it would be picked up somewhere else, here
                    # is a semi bluff.
                    return 'BET', False

        # I hit nothing strong enough, check/fold
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False
