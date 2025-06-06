import logging

from test_suite.test_analyse_my_hand_on_flop_turn_river.test_analyse_my_hand_on_river import has_it_been_three_bet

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

    def turned_nut_house_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_board1_summary,
                                   hand_ratings_board2_summary, hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT,
                                   my_SPR, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor):

        # We are in this function because I have nut house on at least one board
        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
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
            # TODO: Not sure about stronger_draw - it is strong, but worth seeing river?
            # Arguments for both as someone could not have the nut house and instead something on other turn,
            # which I have a strong draw on.
            return 'BET', True  # bet get it in

        # I have nut house one turn and weak draw on other
        if (AMHOT.turned_nut_house_turn1 and hand_ratings_board2_summary.get('weaker_draw')) or \
                (AMHOT.turned_nut_house_turn2 and hand_ratings_board1_summary.get('weaker_draw')):
            # Ideally I don't want to get it in with someone, but if I was aggressor on flop, worth continuing
            # as odds are that opp does not have nut house
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if extra_information.get('i_bet_on_flop'):
                    return 'BET', False
                if has_it_been_three_bet:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False
                    if my_SPR_before_any_betting <= 3 or higest_SPR_of_other_players_in_pot <= 3:
                        # Thought behind SPR of 3 is if I bet 1 and it is raised they will raise it to 3-4
                        return 'BET', False  # get it in
                    # So I am folding if I have higher SPR? - still doesnt' seem right

        # I have nut house one turn and other turn is NOT completed (but I don't have anything, or would be covered above)
        if (AMHOT.turned_nut_house_turn1 and AMHOT.nothing_completed_turn2) or \
                (AMHOT.turned_nut_house_turn2 and AMHOT.nothing_completed_turn1):
            # Here be careful, I would fold to three-bet, what are ppl three-betting?? only the nuts + sth sth
            if has_it_been_three_bet:
                if my_SPR_before_any_betting > 4:
                    # I have better spots?
                    return 'FOLD', False
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    # I think fold to a real 3-bet if I have nothing on other turn
                    return 'CALL', False
                else:
                    if extra_information.get('i_bet_on_flop'):
                        # if I bet on flop, and I have nut house I think worth going with it
                        # or if other board completed? as odds are opp is playing other board
                        # (see directly below this - it is covered there!- where other turn something is completed)
                        return 'BET', False

        # I have nut house one turn and other turn something is completed
        # If I had something on other turn and its completed, that would have been dealt with above
        if (AMHOT.turned_nut_house_turn1 and (AMHOT.did_flush_completed_on_turn2 or AMHOT.did_board_pair_on_turn2 or AMHOT.did_straight_complete_on_turn2)) or \
                (AMHOT.turned_nut_house_turn2 and (AMHOT.did_flush_completed_on_turn1 or AMHOT.did_board_pair_on_turn1 or AMHOT.did_straight_complete_on_turn1)):
            if no_players_to_act_ahead_of_me ==0 or (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3):
                if not guy_to_right_bet_size:
                    return 'BET', False  # semi-bluff
                else:
                    # TODO: See how this plays but may want to change it such that if I have nothing on other board then fold
                    # But even if something weak like ANY flush, then get it in or call.
                    return 'CALL', False  # call and see if I still have nuts on river

            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if my_SPR_before_any_betting <= 2.5 or higest_SPR_of_other_players_in_pot <= 2.5:
                            # SPR is too shallow to fold.
                            return 'CALL', False
                        if AMHOF.flopped_nut_house_on_flop1 or AMHOF.flopped_nut_house_on_flop2:
                            # My nut house on the turn is likely good, given action on flop
                            return 'BET', False

        # See bot_run12_scenario1_turned_nut_house_on_turn; other turned paired/completed opp bet on flop and turn
        # I turned a nut house, which wasn't there on the flop
        if ((AMHOT.turned_nut_house_turn1 and not AMHOF.nut_house_on_flop1) or
                (AMHOT.turned_nut_house_turn2 and not AMHOF.nut_house_on_flop2)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # even 3-bet I am calling
                # TODO: If it has been three-bet and I have nothing on other board, fold?
                return 'CALL', False

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def board_paired_on_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary,
                             hand_ratings_turn2_summary, hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF,
                             AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                             turned_something_weak_turn1, turned_something_weak_turn2, am_i_in_position_to_bettor,
                             higest_SPR_of_other_players_in_pot):

        """
        Note the best hand I have in this function is mediocre like trips, underhouse, second/third nut house.
        If I had any of the nutted houses, it is dealt with before this function overhouse, quads, etc.
        """

        # in other locked functions, I have a condition that if SPR <= 1 then just get it in.
        # in this case I don't think I would do it, if I hit trips for example, have nothing on
        # other turn and the opp bet on the flop. I could be dead.
        # THE EXCEPTION is if I hit trips and top card paired
        # Keep in mind, ***** this function is for any houses that is not the nuts and not strong *******

        # bot_run28 scenario6 turned_trips on both turns, I was aggressor on flop
        # bot_run28 scenario9, same as above
        if AMHOT.turned_trips_turn1 and AMHOT.turned_trips_turn2:
            if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                return 'BET', False
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # Treat nut house separately (top card paired***)
        if AMHOT.turned_nut_house_turn1 or AMHOT.turned_nut_house_turn2:
            return self.turned_nut_house_on_a_turn(no_players_to_act_ahead_of_me, extra_information,
                                                   guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                   hand_ratings_turn2_summary,
                                                   hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2,
                                                   AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot,
                                                   has_it_been_three_bet, higest_SPR_of_other_players_in_pot,
                                                   am_i_in_position_to_bettor)

        # bot_run25_scenario5_trips_non_shared
        # If I have non-shared trips top card paired and something rated or something weak on other board -> BET
        # Also if SPRs are <= 1.5 then BET
        if (AMHOT.turned_trips_non_shared_tcp_turn1 and (any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2 or
                                                               my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5)) or \
            (AMHOT.turned_trips_non_shared_tcp_turn2 and (any([hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary]) or turned_something_weak_turn1 or
                                                               my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5)):
            return 'BET', False

        # GENERAL SITUATION FOR BOARD PAIRED
        # I am IP
        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    # SEMI-BLUFFING
                    # I am one of last to act checked to me and I have trips
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            (AMHOT.nothing_completed_turn2 or hit_anything_hand_ratings_turn2):
                        return 'BET', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            (AMHOT.nothing_completed_turn1 or hit_anything_hand_ratings_turn1):
                        return 'BET', False
                else:
                    # IF SOMEONE BETS AND ONE BOARD IS PAIRED YOU KNOW THEY LIKELY HAVE SOMETHING ON THAT BOARD.
                    # SO BE CAREFUL, YOU ARE BLUFF CATCHING 99% OF THE TIME!
                    # YOU WANT TO MOSTLY PLAY NUTTED HANDS THAT DOMINATES OPP WHEN BOARD PAIRED OR BE THE AGGRESSOR
                    # JUST BE CAREFUL AND PLAY STRONG HANDS IN THIS POSITION
                    # I removed 'stronger_draw' from below next 3 batches, remove it from my physical notes too
                    # I HAVE TRIPS OR WEAKER HOUSE WITH SOMETHING DECENT ON OTHER BOARD
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                 hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_turn2_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                            # SPR too low to fold regardless of action
                            return 'BET', False
                        if extra_information.get('checked_on_flop'):
                            if not has_it_been_three_bet and am_i_in_position_to_bettor:
                                # if I am not in position FOLD, there are better spots
                                return 'CALL', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                 hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_turn1_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:  # SPR too low to fold regardless of action
                            return 'BET', False
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
        # I am OOP
        else:
            # TODO: need to refactor below to be more specific about cases
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1 or AMHOT.turned_nut_house_with_overhouse_avail_turn1) and \
                        any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                             hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                             hand_ratings_turn2_summary.get('shared_nuts')]):
                        return 'BET', False

                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2 or AMHOT.turned_nut_house_with_overhouse_avail_turn2) and \
                        any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                             hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                             hand_ratings_turn1_summary.get('shared_nuts')]):
                        return 'BET', False
                else:
                    # See slightly above, need to refactor this part in general, but for now just adding a scenario I came across
                    # bot_run119_scenario2_85 trips four or more overs, and top set nothing completed on other turn
                    # and either no aggressor or I was aggressor on flop
                    if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_nothing_completed_turn2) or \
                            (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_nothing_completed_turn1):
                        # Consider splitting this out if I am in position to bettor and maybe SPR.
                        # But getting it in is not the worst thing, I have nuts for now plus redraw on other turn
                        return 'BET', False

                    # Someone bet, and I have weak house with something decent on other board
                    # Folding to 3-bet, also can consider folding to bet even, depends.
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                 hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_turn2_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                            return 'BET', False
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                        any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                             hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                             hand_ratings_turn1_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                            return 'BET', False
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False

        # bot_run12_scenario3_nut_house_over_house_avail_checked_on_flop_noth_complete_ob
        if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and turned_something_weak_turn2) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and turned_something_weak_turn1):
            if extra_information.get('checked_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # continue both in position and OOP as unlikely someone has overhouse
                        return 'CALL', False
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    return 'CALL', False
            if guy_to_right_bet_size and not has_it_been_three_bet:
                # so long as it hasn't been 3-bet my hand too strong to fold.
                return 'CALL', False

        # VERY SIMILAR TO ABOVE CASE, BUT I HAVE NOTHING rated ON THE OTHER TURN HERE.
        # bot_run13_scenario3_turned_nut_house_overhouse_avail_checked_on_flop
        if AMHOT.turned_nut_house_with_overhouse_avail_turn1 or AMHOT.turned_nut_house_with_overhouse_avail_turn2:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # Careful here, bluff catcher; I would call both IP or OOP since unlikely someone has overhouse,
                    # since no bet on flop, or I was aggressor on flop
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # Turned any weak house
        if AMHOT.turned_weak_house_turn1 or AMHOT.turned_weak_house_turn2:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            # Careful, bluff catcher ; fold to bet if I am OOP, there are better spots
                            # unlikely someone is betting with nothing, so my house is unlikely good
                            return 'CALL', False

        # bot_run12_scenario2 I hit second nut house with something weak
        # on other turn (two pair with nut flush draw on straight completed board in the actual scenario)
        if extra_information.get('checked_on_flop'):
            # turn1
            if AMHOF.flopped_trips_tcp_flop1 and AMHOT.turned_second_nut_house_turn1:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2:
                            if not has_it_been_three_bet:
                                return 'CALL', False
                else:
                    # Since OOP play more passively, fold to 3 bet but call bet since line from opp doesn't make sense due to check on flop
                    if guy_to_right_bet_size:
                        if any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2:
                            if not has_it_been_three_bet:
                                return 'CALL', False
            # turn2
            if AMHOF.flopped_trips_tcp_flop2 and AMHOT.turned_second_nut_house_turn2:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if any([hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary]) or turned_something_weak_turn1:
                            if not has_it_been_three_bet:
                                return 'CALL', False
                else:
                    # Since OOP play more passively
                    if guy_to_right_bet_size:
                        if any([hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary]) or turned_something_weak_turn1:
                            if not has_it_been_three_bet:
                                return 'CALL', False

        # bot_run23 scenario1 I have trips tcp on FLOP, and hit nut house with over-house on turn.
        # THIS IS THE NUTS, if I have anything on other board, or other board not completed-> BET get it in
        # (N.B. THIS IS THE NUTS BECAUSE THERE WAS TRIPS TOP CARD PAIRED ON FLOP! - THINK ABOUT IT)
        # And if there was action on flop, opp has trips but a higher card came on turn, and if I have that house, 99% of the time it is the nuts.
        # I think someone Betting on flop is important, because what I want to avoid is someone having
        # hit over-house on turn; a bet or call on flop means likely someone has the trips on flop too!
        # If it wasn't bet on flop by either me or opp, then treat it as a normal house with over-house avail!
        if extra_information.get('i_bet_on_flop') or extra_information.get('opp_bet_on_flop'):
            # turn1
            if AMHOF.flopped_trips_tcp_flop1 and AMHOT.turned_nut_house_with_overhouse_avail_turn1:
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                if any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2:
                    if not guy_to_right_bet_size:
                        return 'BET', True
                    else:
                        # Even if 3-bet if I have something on other board worth calling at least
                        # Since other board is not completed
                        return 'CALL', False
                if AMHOT.nothing_completed_turn2:
                    if not guy_to_right_bet_size:
                        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                            return 'BET', False
                        else:
                            # I have nothing on other turn, check and call or bet on river
                            return 'CALL', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                        # If it has been 3-bet, I think just fold, since I don't have anything on other turn
                        # And likely other guy has nut house too
                else:
                    if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                            no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                        if not guy_to_right_bet_size:
                            return 'BET', False
            # turn2 - same as above logic
            if AMHOF.flopped_trips_tcp_flop2 and AMHOT.turned_nut_house_with_overhouse_avail_turn2:
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                if any([hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary]) or turned_something_weak_turn1:
                    if not guy_to_right_bet_size:
                        return 'BET', True
                    else:
                        # Even if 3-bet if I have something on other board worth calling at least
                        # Since other board is not completed
                        return 'CALL', False
                if AMHOT.nothing_completed_turn1:
                    if not guy_to_right_bet_size:
                        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                            return 'BET', False
                        else:
                            # I have nothing on other turn, check and call or bet on river
                            return 'CALL', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                        # If it has been 3-bet, I think just fold, since I don't have anything on other turn
                        # And likely other guy has nut house too
                else:
                    if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                            no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                        if not guy_to_right_bet_size:
                                return 'BET', False

        # bot_run73 hit second nut house (tcp), other turn was completed from flop (flush completed)
        # checked on flop. I am OOP. I should BET and fold to any raise.
        # And check call a BET on the river
        if extra_information.get('checked_on_flop'):
            if (AMHOF.is_flush_completed_on_flop1 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_second_nut_house_turn2) or \
                    (AMHOF.is_flush_completed_on_flop2 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_second_nut_house_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        ######################
        # semi-bluffs
        ######################
        # bot_run13_scenario2_both_boards_paired_nut_house_with_overhouse_avail_and_noth_on_ob
        # (no one bet in scenario, but if someone did we would be here)
        # I don't have anything on paired board but something on other board, in position and checked to me with decent SPR
        if (AMHOT.did_board_pair_on_turn1 and (hand_ratings_turn2_summary.get('stronger_draw') or hand_ratings_turn2_summary.get('shared_nuts'))) or \
                (AMHOT.did_board_pair_on_turn2 and (hand_ratings_turn1_summary.get('stronger_draw') or hand_ratings_turn1_summary.get('shared_nuts'))):
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if no_players_to_act_ahead_of_me == 0 or (
                        no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3):
                    if (higest_SPR_of_other_players_in_pot >= 4 and my_SPR_before_any_betting >= 4) or (
                            higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                        # I want to be in position in case someone calls, then easier decision on the river.
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # EXPLOIT BLUFF - this is if I was aggressor on flop and it is heads up and;
        # I am in position and it is checked to me, SPR >= 3 both opp and me
        # OR
        # If it is heads up, I was aggressor on flop, and I and OOP, SPR >= 3
        # IF FLOP NOT PAIRED BUT TURN PAIRED.
        # *** When I write this I have draws in mind that I bet in position on flop! ***
        # test_bot_run_scenario4 it worked!
        if no_players_in_pot <= 2 and extra_information.get('i_bet_on_flop'):
            if not AMHOF.is_board_paired_on_flop1 and AMHOT.did_board_pair_on_turn1:
                if no_players_to_act_ahead_of_me == 0 and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False

            if not AMHOF.is_board_paired_on_flop2 and AMHOT.did_board_pair_on_turn2:
                if no_players_to_act_ahead_of_me == 0 and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False
        # bot_run113 continuation from the flop
        # again if face any resistance, fold. Unless SPR is shallow, then get it in.
        if AMHOF.house_bcp_not_shared_flop1 or AMHOF.house_bcp_not_shared_flop2:
            if extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False

        # bot_run111_scenario2 hit second nut flush on turn, and trips on other turn
        # I am in position and it is checked to me; even if only second nut flush I should bet as semi-bluff; or maybe take free card and call on river?
        if (AMHOT.turned_second_nut_flush_turn1 and AMHOT.turned_trips_turn2) or \
                (AMHOT.turned_second_nut_flush_turn2 and AMHOT.turned_trips_turn1):
            if no_players_to_act_ahead_of_me == 0 or (
                    no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            # I am OOP
            else:
                if extra_information.get('checked_on_flop'):
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        # calling down, my hand is too strong to fold
                        return 'CALL', False

        # bot_run110 I bet on flop with top set and nut flush draw on other flop, nothing completed on either flops
        # turn other board paired and I still have top set nothing completed on one turn, should BET if I am IP heads up, even three ways
        # N.B. this is a semi-bluff, but odds are pp does not have house.
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1)):
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                # if guy_to_right_bet_size:
                #     # check what the SPR of bettor is?
                #     # important as I could be drawing dead/slim if he has house
                #     return 'CALL', False
                if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    # We could be full ring play here - very much a semi-bluff
                    return 'BET', False
                # Add here if I bet and someone raises and SPR <= 2 or 2.5 then go with it

        # bot_run119_scenario2 checked on flop I have trips tcp on one turn
        # other turn I have top set with flush draw (code without flush draw too)
        # straight completed.
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_some_flush_draw_turn2) or \
                    (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_some_flush_draw_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # I am calling both BETs and three bets, I have too much equity
                    return 'CALL', False
            # Same as above but I only have top set on non-paired board no flush draw, and straight is completed
            if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_turn2) or \
                    (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # if I have top set and no straight completed, go ALL IN
                    if not AMHOT.did_straight_complete_on_turn1 and not AMHOT.did_straight_complete_on_turn2:
                        return 'BET', False
                    # Here the straight is completed on the turn I have top set:
                    # Only call if it has not been 3-bet otherwise likely someone has house
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run103_scenario3 continuation from where I semi bluff flop, on turn I still have trips or house and
        # any straight on other board, I am IP checked to me -> BET
        # N.B. made_hand_but_pot_dominated covers all the smaller houses ONLY!
        if extra_information.get('i_bet_on_flop') and no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
            if ((hand_ratings_turn1_summary.get('made_hand_but_pot_dominated') or AMHOT.turned_trips_turn1) and AMHOT.turned_some_straight_turn2) or \
                    ((hand_ratings_turn2_summary.get('made_hand_but_pot_dominated') or AMHOT.turned_trips_turn2) and AMHOT.turned_some_straight_turn1):
                if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Check folding, my hand is not strong enough
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def flush_completed_on_turn_play(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                     hand_ratings_board1_summary, hand_ratings_board2_summary,
                                     hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                     my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, SPR_of_table_not_including_me,
                                     higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor):
        """
        In this function my best hand is mediocre/exploit, i.e. it won't be the nuts.
        Because nut flush and anything strong would have been dealt before this function.
        So if I have second nuts, or if it is 3-handed or less, I will exploit in certain spots.
        """
        # bot_run47_scenario4 hit second nut flush on both boards, checked on flop, call a bet on turn and river
        # as long as it has NOT been 3-bet
        if AMHOT.turned_second_nut_flush_turn1 and AMHOT.turned_second_nut_flush_turn2:
            if extra_information.get('checked_on_flop'):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # I have second nut flush & something decent on other board
        # TODO: check that I FOLD on river if opp continues aggression?
        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if AMHOT.turned_second_nut_flush_turn1 and any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                                                hand_ratings_board2_summary.get('stronger_draw'),
                                                                hand_ratings_board2_summary.get('shared_nuts')]):
                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            if my_SPR >= 4:
                                return 'CALL', False
                    else:
                        return 'BET', False
                if AMHOT.turned_second_nut_flush_turn2 and any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                                                hand_ratings_board1_summary.get('stronger_draw'),
                                                                hand_ratings_board1_summary.get('shared_nuts')]):

                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            if my_SPR >= 4:
                                return 'CALL', False
                    else:
                        return 'BET', False

        # bot_run47_scenario8 I bet on flop and hit some flush above 10 one turn and other hit nut straight on closed board
        # BET from any position, although I am losing to nut flush, I am beating any non-flushes,
        # and 3/4ing someone with same straight on other board without the nut flush
        # THE THOUGHT behind getting it in is that opp with nut straight may likely get it in. My hand is generally quite strong.
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if (AMHOT.turned_nut_flush_above_ten_turn1 and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C') or \
                    (AMHOT.turned_nut_flush_above_ten_turn2 and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1 == 'C'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # not quite sure, call for now but see what happens in future
                        return 'CALL', False

        # SEMI-BLUFFING
        # bot_run60_scenario1 I am in position flush completed on turn, checked to me and I have greater than 10 high flush on one turn,
        # Other turn in game straight completed; but I think I would just BET as semi-bluff here, and fold to any resistance.
        # being in position if any callers I can check down on river and realise my equity
        if extra_information.get('checked_on_flop'):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                # important only bet if pot is not too big and bet is enough for opp to fold
                if higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                    if (not AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_nut_flush_above_ten_turn1) or \
                        (not AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_nut_flush_above_ten_turn2):
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # SEMI-bluffing
        # bot_run47 scenario10 I was aggressor on flop, flush completed (which I don't have) one turn
        # on other turn I have either two flush draws or one nut flush draw
        # and I am IP (this is crucial)
        if extra_information.get('i_bet_on_flop') and (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3):
            if (AMHOT.did_flush_completed_on_turn1 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_double_flush_draw_turn2)) or \
                (AMHOT.did_flush_completed_on_turn2 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_double_flush_draw_turn1)):
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # I am IP
        # SEMI-BLUFFING!!! Flush completed which I don't have but have something on the other turn
        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    if AMHOT.did_flush_completed_on_turn1:
                        if any([hand_ratings_board2_summary.get('strong_backup_hand'),
                                hand_ratings_board2_summary.get('stronger_draw'),
                                hand_ratings_board2_summary.get('shared_nuts')]):
                            if my_SPR_before_any_betting >= 3:
                                return 'BET', False
                    if AMHOT.did_flush_completed_on_turn2:
                        if any([hand_ratings_board1_summary.get('strong_backup_hand'),
                                hand_ratings_board1_summary.get('stronger_draw'),
                                hand_ratings_board1_summary.get('shared_nuts')]):
                            if my_SPR_before_any_betting >= 3:
                                return 'BET', False

        # EXPLOIT bot_run42_scenario6
        # I have bare ace on flush completed one turn.
        # On other turn, it is either not completed, or straight completed and I have set on it
        # It was checked all the way on flop, and checked to me on turn
        # SPR of everyone is >= 2.5 -> BET
        # Where is WENT WRONG: bot_run83_scenario3, and this fixes that
        my_hand = list(map(list, zip(self.num_list, self.suit_list)))
        if extra_information.get('checked_on_flop'):
            if AMHOT.did_flush_completed_on_turn1 and [AMHOT.nut_flush_nums_turn1,
                                                       AMHOT.nut_flush_suit_turn1] in my_hand:
                if AMHOF.nothing_completed_flop2 or (
                        AMHOF.nothing_completed_flop2 and AMHOT.did_straight_complete_on_turn2) or (
                        AMHOF.is_straight_completed_on_flop2 and AMHOT.turned_some_set_turn2):
                    if not guy_to_right_bet_size and higest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                        if no_players_to_act_ahead_of_me <= 1:
                            return 'BET', False
            if AMHOT.did_flush_completed_on_turn2 and [AMHOT.nut_flush_nums_turn2,
                                                       AMHOT.nut_flush_suit_turn2] in my_hand:
                if AMHOF.nothing_completed_flop1 or (
                        AMHOF.nothing_completed_flop1 and AMHOT.did_straight_complete_on_turn1) or (
                        AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_some_set_turn1):
                    if not guy_to_right_bet_size and higest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                        if no_players_to_act_ahead_of_me <= 1:
                            return 'BET', False

        # Blanket SEMI-BLUFF
        # TODO: potentially to add more if missing, not sure it is thinking back in terms of flush bluffing
        # if I was aggressor on flop with draws (I will always be in position),
        # and it was checked to meon turn with flush completing -> BET if SPR is high enough
        # IN PARTICULAR HEADS UP?
        # I am in position heads up, BET on flop, it is checked ot me on the turn, and flush is completed on one flop at least
        if extra_information.get('i_bet_on_flop') and no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
            if AMHOT.did_flush_completed_on_turn1 or AMHOT.did_flush_completed_on_turn2:
                if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    return 'BET', False

        # bot_run97_scenario3 turned closed nut straight wasn't there on flop
        # other turn flush completed, opp bet on flop then checked to me on turn heads up, I have set on flush completed turn
        # To make it simpler, I have nuts with redraw IP -> BET
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_flush_completed_on_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_flush_completed_on_turn1):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # If it is 3-bet someone has nut flush and I'm not getting rolled necessary but maybe
                    # if they have the nut straight too but I have set redraw too.
                    # TODO: add that if I BET and it was raised and back to me and I'm last to act to call!!!
                    return 'CALL', False

        # SEMI-BLUFF blanket - if I am IP and hit nut straight checked to me and I am last to act
        if no_players_to_act_ahead_of_me == 0 or (no_players_in_pot <= 3 and extra_information.get('checked_on_flop') and no_players_to_act_ahead_of_me <= 1):
            if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                # If SPR's any lower, I would check and take a free card on the river. And semi-bluff/bet for value then.
                if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
                    return 'BET', False

        # bot_run103 flush completed and I have 10 high flush, other flop/turn I have top set nut flush draw and on turn straight completed
        # If BET I should call at least if SPR >= 3
        if (AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_nut_flush_above_ten_turn1 and AMHOT.turned_top_set_turn2 and AMHOT.turned_nut_flush_draw_turn2) or \
                (AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_nut_flush_above_ten_turn2 and AMHOT.turned_top_set_turn1 and AMHOT.turned_nut_flush_draw_turn1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # check/folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def turned_top_set_nothing_completed_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                   hand_ratings_board1_summary, hand_ratings_board2_summary,
                                                   hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                   my_SPR_before_any_betting, no_players_in_pot, SPR_of_table_not_including_me,
                                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor):

        # if we are in here, it means I have top_set_nothing_complete on at least one turn
        # if SPR is low, then just get it in regardless of other turn as long as other
        # Can't think of an example where I wouldn't get it in if SPR <= 1 between myself or opp
        # bot_run13_scenario1 - top_set_two_toned_board_nothing_complete_ob_low_SPR
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
                return 'BET', True

        # Continuation from bot_run8 scenario2_on_flop, scenario2_turn_continued_aggression_from_flop_with_second_nuts_and_nuts
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_second_nut_straight_turn2 and AMHOF.flopped_second_nut_straight_flop2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turned_second_nut_straight_turn1 and AMHOF.flopped_second_nut_straight_flop1):
            if extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    # BAD SCENARIO IS IF OPP HAS NUT STRAIGHT AND DRAWING ON MY SET TURN
                    # FOLD if 3-bet?
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # if turn where I have top set is one-toned, then I think should call off
                        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turn1_rainbow) or \
                            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turn2_rainbow):
                            return 'CALL', False

        # top set one turn nothing completed and something rated on other
        # Play should depend on how draw heavy turn is where I have top set, AND on how strong my other rated hand is!
        if (AMHOT.turned_top_set_nothing_completed_turn1 and hit_anything_hand_ratings_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and hit_anything_hand_ratings_turn1):
            # TODO: CONSIDER splitting this out into different scenarios- DONEish, add more later if needed
            # e.g. if I have nut straight here vs. weak draw it is raising and getting it in here
            # in both cases, but should not be doing that.
            # See bot_run29_scenario2 on turn.

            # turn where I have top set less draw heavy
            if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turn1_rainbow) or \
                    (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turn2_rainbow):
                # top set one-toned, should get it in for sure
                return 'BET', True

            # other turn where I don't have top set I have something strong
            if (AMHOT.turned_top_set_nothing_completed_turn1 and any(hand_ratings_board2_summary[rated] for rated in hand_ratings_board2_summary if rated !='weaker_draw')) or \
                    (AMHOT.turned_top_set_nothing_completed_turn2 and any(hand_ratings_board1_summary[rated] for rated in hand_ratings_board1_summary if rated !='weaker_draw')):
                return 'BET', True
            # Bottom of this function I default BET if I am in position if I am OOP and have nothing on the other flop, avoid betting, as I
            # could be getting rolled!

        # bot_run47_scenario12 I have top set nothing completed and no flush draw on this turn
        # other turn I have top pair with other pair and nothing completed and no flush draw, and I CHECK?
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turn1_rainbow and (
                AMHOT.nothing_completed_turn2 or AMHOT.turned_two_pair_with_top_pair_turn2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turn2_rainbow and (
                        AMHOT.nothing_completed_turn1 or AMHOT.turned_two_pair_with_top_pair_turn1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if am_i_in_position_to_bettor:
                    # pretty strong, and I dominate some hands, may be worth getting it in regardless of position if it is three bet and/or position?
                    return 'CALL', False


        # SEMI-bluffing
        # I removed one scenario here where I have top set nothing completed one turn and on the other
        # I have nothing, but nothing is completed.
        # At the end of this function I include a blanket BET where if I am in position and no one BET, then I BET.
        # TODO: what is missing is if I have anything on other non-completed turn, and someone bets and I am OOP - I fold this atm, but
        # may be worth calling. ESPECIALLY IF THERE ARE OTHERS WHO CALLED IN THE POT!


        # bot_run25 scenario1 top_set_noth_completed one turn, other turn straight completed
        # (but I have some re-draw to higher straight/wrap OR any set OR flush draw is on board with higher straight possible)
        # Crucially SPR is >= 2.5 and someone is betting into us who is in position to us. Would I fold if it was less though?
        # I wouldn't fold so let's ignore SPR for now. - THINK about this one. The idea is that there is enough for opp to
        # fold on river too.
        # Actually I think only call if SPR >= 3. You have to have implied odds for river
        # Because the straight is unlikely to change. In video it is 2-3 so let's say 2 for now.
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_nut_straight_draw_turn2) or (
                AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and  AMHOT.turned_nut_straight_draw_turn1):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # TODO: CONSIDER ADDING SPR CONDITION HERE or call 3-bet?
                    # I think I would call, if I have the NUT WRAP on the straight compelted board
                    return 'CALL', False
                # If checked to me check and take free card - I think; could bet tbh

        # Similar to above scenario; I have nut flush draw on straight completed turn
        # CRUCIALLY SPR is around 3-5 here, which is a VERY AWKWARD SPR on the river if I BET OOP and someone calls.
        # Because most river cards will complete the board in some way.
        # So with this SPR (say between 3-5), better to CHECK RAISE.
        # We don't mind taking a free card, but if OPP BETS I don't mind getting it in.
        # bot_run60_scenario2
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_some_flush_draw_on_turn2 or AMHOT.turned_some_set_turn2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_some_flush_draw_on_turn1 or AMHOT.turned_some_set_turn1)):
            if 2.5 <= higest_SPR_of_other_players_in_pot <= 6 and 2.5 <= my_SPR_before_any_betting <= 6:
                return 'BET', True
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if has_it_been_three_bet and my_SPR_before_any_betting >= 4 and higest_SPR_of_other_players_in_pot >=4:
                        # fold on the river if bad rivers come.
                        return 'CALL', False
        
        # SEMI-BLUFFING
        # bot_run40_scenario1
        if AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.turn1_rainbow or AMHOT.turned_some_flush_draw_on_turn1):
            # N.B. second condition below guarantees no higher straight was completed
            if AMHOF.low_closed_straight_on_flop2 and (AMHOT.turn2_nums[0] - AMHOT.turn2_nums[1] >= 3):
                if not guy_to_right_bet_size:
                    return 'BET', False
        if AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.turn2_rainbow or AMHOT.turned_some_flush_draw_on_turn2):
            # N.B. second condition below guarantees no higher straight was completed
            if AMHOF.low_closed_straight_on_flop1 and (AMHOT.turn1_nums[0] - AMHOT.turn1_nums[1] >= 3):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # BLANKET SEMI-BLUFF
        # a few missed opportunities where I have top-set nothing completed one turn and other one either not completed or completed
        # I should bet if it is checked to me, if raised then FOLD for now, but add more later as I face more scenarios
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_top_set_nothing_completed_turn2:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        # After some thinking if SPR is in the 3 range or higher, worth taking free card, no harm
                        # If SPR <= 1 btw me and opp then I BET higher up in the function.
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # bot_run103_scenario2 top set with second nut flush draw one turn.
        # other turn second nut flush draw with overpair; non-obv straight completed on turn.
        # My SPR is roughly 2.1
        # I am in position in scenario and it bet which is great.
        # But when I change to OOP, it checks, but with this SPR I want to get it in.
        # THIS CODE ONLY DEALS WITH OOP with SPR <= 2.5, to BET. So I will code the hand I want to do this with.
        # N.B. I don't add condition that I have flush draw on top set board because of low SPR
        # TODO:maybe: add later weird straight completing on other board because that's what happened in the scenario.
        if (AMHOT.turned_top_set_nothing_completed_turn1 and not AMHOF.is_straight_completed_on_flop2 and AMHOT.turned_some_flush_draw_on_turn2 and (
                AMHOT.turned_some_set_turn2 or AMHOT.any_two_pair_in_my_hand_turn2 or AMHOT.turned_any_straight_draw_turn2 or AMHOT.turned_some_wrap_draw_turn2)) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and not AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_some_flush_draw_on_turn1 and (
                AMHOT.turned_some_set_turn1 or AMHOT.any_two_pair_in_my_hand_turn1 or AMHOT.turned_any_straight_draw_turn1 or AMHOT.turned_some_wrap_draw_turn1)):
            # do not change 2.2
            # TODO: make sure follow on river, I go all in no matter what from here
            if my_SPR_before_any_betting <= 2.2 or higest_SPR_of_other_players_in_pot <= 2.2:
                return 'BET', False

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def turned_nut_straight_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                      hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                      hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                      my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, am_i_in_position_to_bettor,
                                      higest_SPR_of_other_players_in_pot):

        # two helpers to be used further down below
        straight_completed_on_flop1 = True if AMHOF.is_straight_completed_on_flop1 else False
        straight_completed_on_flop2 = True if AMHOF.is_straight_completed_on_flop2 else False
        straight_completed_on_turn_not_flop1 = True if hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1 else False
        straight_completed_on_turn_not_flop2 = True if hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2 else False

        # Not sure if this and directly below this is any different
        if my_SPR_before_any_betting <= 1 and higest_SPR_of_other_players_in_pot <= 1:
            if straight_completed_on_turn_not_flop1 or straight_completed_on_turn_not_flop2:
                return 'BET', False

        # dec_X10_2024 - scenario2_low_spr_turned_nut_straight_one_board
        # bot_run38_scenario2
        if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
            # N.B. Any higher SPR I would want something on other turned, as I could be getting rolled
            # and I have enough to get away from the hand.
            if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
                return 'BET', False

        # See bot_run28 scenario5; nut straight one turn and strong draw on other
        # If I have stronger_draw on one turn and the nut straight on the other.
        if ((straight_completed_on_turn_not_flop1 or straight_completed_on_flop1) and hand_ratings_turn2_summary.get('stronger_draw')) or\
            ((straight_completed_on_turn_not_flop2 or straight_completed_on_flop2) and hand_ratings_turn1_summary.get('stronger_draw')):
            return 'BET', True

        # bot_run40_scenario6 nut straight with second set on one turn, other turn top two pair second nut flush draw; no straight was completed
        # on this turn on the flop, and I was aggressor on flop, but me being aggressor isn't to main thing, just my hand is too strong -> GET IT IN
        # If I have nut straight with decent redraw one turn, and other turn something decent like two pair with flush draw -> GET IT IN
        if (AMHOT.turned_nut_straight_turn1 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1 or AMHOT.turned_some_set_turn1) and
                (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2) and (AMHOT.turned_top_two_pair_regardless_of_straight_compl_turn2 or
                    AMHOT.turned_two_pair_with_top_pair_regardless_of_straight_compl_turn2)) or \
            (AMHOT.turned_nut_straight_turn2 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2 or AMHOT.turned_some_set_turn2) and
                (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1) and (AMHOT.turned_top_two_pair_regardless_of_straight_compl_turn1 or
                     AMHOT.turned_two_pair_with_top_pair_regardless_of_straight_compl_turn1)):
            # GET IT IN
            return 'BET', True

        # Continuation from above, I think if it was checked on the flop or I was aggressor, and I have nut straight and strong_backup_hand
        # this is like top two pair or any set etc. Then I should get it in too
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if ((straight_completed_on_turn_not_flop1 or straight_completed_on_flop1) and hand_ratings_turn2_summary.get('strong_backup_hand')) or \
                ((straight_completed_on_turn_not_flop2 or straight_completed_on_flop2) and hand_ratings_turn1_summary.get('strong_backup_hand')):
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if am_i_in_position_to_bettor:
                        # I am defo getting it in, but if I am in position I think maybe worth calling?
                        # Since still not guaranteed that I have nuts
                        return 'CALL', False
                    return 'BET', True

        # nut straight MADE ON TURN and NOT on flop
        # I had made_hand_but_pot_dominated here before but no need ALL cases are covered in board_paired if board is
        # paired, so it will never reach here.
        if ((straight_completed_on_turn_not_flop1 and hand_ratings_turn2_summary.get('strong_backup_hand')) or
           (straight_completed_on_turn_not_flop2 and hand_ratings_turn1_summary.get('strong_backup_hand'))):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                # Not sure what to differentiate, my hand is too strong to do anything but get it in.
                if extra_information.get('opp_bet_on_flop') and has_it_been_three_bet and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    # Only scenario I can think of folding; because here I could be getting rolled if opp has top set on other board and a draw on board where I have nut straight
                    return 'FOLD', False
                return 'BET', True

        # Same as directly below this but I want to get it in
        # bot_run42_scenario5 nut straight one turn and some set with inside straight draw on other turn
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_some_set_turn2 and (AMHOT.turned_inside_straight_draw_turn2 or AMHOT.turned_any_straight_draw_turn2)) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_some_set_turn1 and (AMHOT.turned_inside_straight_draw_turn1 or AMHOT.turned_any_straight_draw_turn1)):
            return 'BET', True

        # Nut wrap on rainbow board is rated weaker_draw, which is right
        # but if I have nut straight one turn and nut wrap other, I think it's worth a raise!- as opp may not have nut straight
        # bot_run47_scenario1, especially if nut straight was not there on flop OR flop was checked
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turn2_rainbow and not AMHOF.is_straight_completed_on_flop1) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turn1_rainbow and not AMHOF.is_straight_completed_on_flop2):
            return 'BET', True

        # bot_run97_scenario4 nut straight one turn CLOSED (wasn't there on flop) other turn I have
        # some flush draw with set on straight completed turn.
        # It is rated weak draw, which is fair since the flush draw is baby
        # But I'd 100% would like to get this in, so adding extra code here to do that
        # TODO: perhaps add EITHER i was aggressor on flop/no aggressor OR straight is completed on other turn where I don't have nut straight
        if (straight_completed_on_turn_not_flop1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.turned_some_flush_draw_on_turn2 and AMHOT.turned_some_set_turn2) or \
                (straight_completed_on_turn_not_flop2 and AMHOT.open_or_closed_straight_turn2 == 'C' and AMHOT.turned_some_flush_draw_on_turn1 and AMHOT.turned_some_set_turn1):
            return 'BET', False

        # This scenario flowed throug directly below this, but I want to be more aggro with this particular hand
        # bot_run110_scenario3 nut straight closed with flush redraw, and other board I have wrap (flop was rainbow but turn not so much)
        # Since I am getting in make sure flush is above 10.
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_flush_draw_above_ten_turn1 and AMHOF.is_flop2_rainbow and AMHOT.turned_nut_wrap_draw_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_flush_draw_above_ten_turn2 and AMHOF.is_flop1_rainbow and AMHOT.turned_nut_wrap_draw_turn1):
            return 'BET', True

        # same as above nut straight MADE ON TURN, but with weaker draw
        if (straight_completed_on_turn_not_flop1 and hand_ratings_turn2_summary.get('weaker_draw')) or \
                (straight_completed_on_turn_not_flop2 and hand_ratings_turn1_summary.get('weaker_draw')):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                # position is crucial, esp when my hand is more vulnerable.
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # I am OOP here so dangerous
                # Check and take free river, unless I was aggressor on flop?
                if extra_information.get('i_bet_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if guy_to_right_bet_size and am_i_in_position_to_bettor and not has_it_been_three_bet:
                    return 'CALL', False
                # TODO: One more to MAYBE add, I am oop someone in position to me bets and it was checked on flop, or opp bet on flop?

        # Unlike above, nut straight here MADE ON FLOP, and SAME NUT STRAIGHT ON TURN
        if hand_ratings_turn1_summary.get('shared_nuts') and straight_completed_on_flop1:
            if hand_ratings_turn2_summary.get('strong_backup_hand'):
                # TODO: ONE CAVEAT:
                # if river SPR is awkward after check raising turn, and you nut straight is vulnerable
                # then may be worth playing more passively! - leave it like this for now and see what happens.
                return 'BET', True

            if hand_ratings_turn2_summary.get('weaker_draw'):
                # One hand I have 'nothing' basically; weaker draw so I think play this passively, especially OOP.
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # if I am OOP take free card, my hand isn't super super strong
                # unless it was checked on flop?
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Same as second half of the above but turns switched around
        if hand_ratings_turn2_summary.get('shared_nuts') and straight_completed_on_flop2:
            if hand_ratings_turn1_summary.get('strong_backup_hand'):
                # TODO: ONE CAVEAT:
                # if river SPR is awkward after check raising turn, and you nut straight is vulnerable
                # then may be worth playing more passively! - leave it like this for now and see what happens.
                return 'BET', True

            if hand_ratings_turn1_summary.get('weaker_draw'):
                # One hand I have 'nothing' basically; weaker draw so I think play this passively, especially OOP.
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # if I am OOP take free card, my hand isn't super super strong
                # unless it was checked on flop?
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False
        # SEMI-BLUFF
        # I have nut straight on one turn that was made on the TURN, and nothing on other turn;
        if straight_completed_on_turn_not_flop1 or straight_completed_on_turn_not_flop2:
            # I AM IP
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    if guy_to_right_bet_size and not has_it_been_three_bet:  # bluff catcher, could fold to make it easier, esp since I have nothing on other turn
                        return 'CALL', False
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False
            else:
                # I AM OOP
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # bluff catching
                    if am_i_in_position_to_bettor:
                        return 'CALL', False

        # bot_run63_scenario1 I have nut straight on flop and turn was checked on flop
        # on other turn I have straight_draw_to_non_nut_straight straight completed and a flush draw.
        # Someone bet, I should call at the very least.
        # TODO: check that both straights aren't similar or I could be getting rolled!
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if AMHOF.flopped_nut_straight_flop1 and AMHOT.turned_nut_straight_turn1:
                if (AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn2 and AMHOT.turned_some_flush_draw_on_turn2) or (
                        AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn2 and AMHOT.turned_some_set_turn2):
                    return 'BET', True
                if AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn2 or AMHOT.turned_some_flush_draw_on_turn2 or AMHOT.turned_some_set_turn2:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False
            # same as above but with turns switched around
            if AMHOF.flopped_nut_straight_flop2 and AMHOT.turned_nut_straight_turn2:
                if (AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn1 and AMHOT.turned_some_flush_draw_on_turn1) or (
                        AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn1 and AMHOT.turned_some_set_turn1):
                    return 'BET', True
                if AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn1 or AMHOT.turned_some_flush_draw_on_turn1 or AMHOT.turned_some_set_turn1:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # FOLD CAUTIONARY EXAMPLE - bot_run25_scenario2_turn
        # I have nut straight on one turn nothing on other, but the turn I have nut straight on is draw heavy.
        # SPR's are NOT shallow. Folding is the right thing.

        # bot_run83_scanerio1 nut straight AKQJ10 one turn, other I have set on a weird straight completed on turn
        # there was no straight on either flops. I should defo get it in.
        # Logic is that I have the nuts and a draw
        # TODO: MAYBE; check that the two straights are made up of the same/similar cards, otherwise more likely for opp to have nut straight on both
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.not_obvious_straight_completed_on_turn2 and AMHOT.turned_some_set_turn2) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.not_obvious_straight_completed_on_turn1 and AMHOT.turned_some_set_turn1):
            return 'BET', False

        # Blanket SEMI-bluff if I am in position and have any nut straight, and everyone has checked -> BET
        if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run103_scenario5 I have nut straight closed with either top set or nut flush draw one flop
        # Importantly I did not have straight on flop, but there was a straight on the flop
        # Other flop nothing is completed
        if (AMHOF.is_straight_completed_on_flop1 and not AMHOF.flopped_nut_straight_flop1 and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and
            (AMHOT.turned_top_set_turn1 or AMHOT.turned_nut_flush_draw_turn1) and AMHOT.nothing_completed_turn2) or \
            (AMHOF.is_straight_completed_on_flop2 and not AMHOF.flopped_nut_straight_flop2 and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and
             (AMHOT.turned_top_set_turn2 or AMHOT.turned_nut_flush_draw_turn2) and AMHOT.nothing_completed_turn1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # even calling three-bet because of my re-draw on nut straight board
                return 'CALL', False

        # SEMI-BLUFF BLANKET - if I hit nut straight closed on the turn, and other board board not paired and no flush completed
        # bot_run120_scenario2 checked on flop and checked to me on turn OOP multi-way
        # I have nut straight closed and some flush draw on other turn
        # Nut straight closed is enough to BET
        if extra_information.get('checked_on_flop') or extra_information('i_bet_on_flop'):
            if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2) or \
                    (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2 == 'C' and not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False


        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def straight_completed_on_turn_analysis(self, no_players_to_act_ahead_of_me, extra_information,
                                            guy_to_right_bet_size, hand_ratings_turn1_summary,
                                            hand_ratings_turn2_summary, hit_anything_hand_ratings_turn1,
                                            hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                            my_SPR_before_any_betting, no_players_in_pot,
                                            has_it_been_three_bet, am_i_in_position_to_bettor,
                                            higest_SPR_of_other_players_in_pot):
        # bot_run47_scenario9 SPR <= 2.5; I was aggressor on flop
        # One turn I have set with some flush draw (non-obv str8 completed), other turn I turned some straight nut flush draw
        # TODO: if it is multi-way getting it in is not so ideal as I have a draw on both turns potentially, but heads up for sure get it in
        # OR if I am in position and it is checked to me then BET.
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.not_obvious_straight_completed_on_turn1 and AMHOT.turned_some_set_turn1 and AMHOT.turned_some_flush_draw_on_turn1 and
                AMHOT.turned_some_straight_turn2 and AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2) or \
                (AMHOT.not_obvious_straight_completed_on_turn2 and AMHOT.turned_some_set_turn2 and AMHOT.turned_some_flush_draw_on_turn2 and
                 AMHOT.turned_some_straight_turn1 and AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1):
                if no_players_in_pot == 2:
                    return True, 'BET', False
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return True, 'CALL', False
                        # if it has been 3-bet should I FOLD?
                        # TODO: come back later, calling for now as equity wise I'm not doing too badly if we get it in.
                        return True, 'CALL', False
                else:
                    # take a free card rather than betting OOP;
                    # Check calling a BET or checking a non-bet
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # bot_run60_scenario3 - very important to read test function description;
        # if I have nut CLOSED straight on flop, and then some straight on turn, the straight
        # is still likely good, because a very weird straight makes the nuts now, unlikely opp
        # has nut straight.
        # N.B. ABOVE IS TRUE IF IT WAS BET BY SOMEONE, otherwise it is very possible for someone to have turned straight! randomly!
        # Other turn I have two inside straight draws to the nuts and some flush draw above 10.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOT.turned_some_straight_turn1 and
            ((AMHOT.turned_flush_draw_above_ten_turn2 and AMHOT.turned_inside_straight_draw_turn2) or any([hand for hand in (hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary)]))) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOT.turned_some_straight_turn2 and
             ((AMHOT.turned_flush_draw_above_ten_turn1 and AMHOT.turned_inside_straight_draw_turn1) or any([hand for hand in (hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary)]))):
            # FOLLOWING exact same logic as above scenario.
            if no_players_in_pot == 2:
                return True, 'BET', False
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
                    # TODO: if we are here it is multi-way and it has been three-bet, likely someone has nut straight so let it fold.
            else:
                if extra_information.get('i_bet_on_flop') or extra_information.get('opp_bet_on_flop'):
                    # See description above why it is important for someone to have BET on the flop.
                    # Makes having the nut straight far less likely if there is a bet and a call.
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                # Otherwise if it was checked on flop, and I am OOP take a free card.
                if not has_it_been_three_bet:
                    return True, 'CALL', False

        # SEMI-BLUFF
        # bot_run96 scenario4 I am in position, it was checked on flop, on turn another straight completed.
        # It is checked to me and I have a set on both turns and flush draw on at least one of them
        # ADDING also if I have just set on both straight completed turns; it's hard for opp to raise unless they have both
        # straights, so IP it's fine to BET and fold to any resistance. But fold if anyone bet, equity is not great
        if extra_information.get('checked_on_flop'):
            if AMHOF.is_straight_completed_on_flop1 or AMHOF.is_straight_completed_on_flop2:
                if (AMHOT.did_straight_complete_on_turn1 and AMHOT.did_straight_complete_on_turn2) or \
                    (AMHOT.did_straight_complete_on_turn1 and AMHOT.nothing_completed_turn2) or \
                    (AMHOT.nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn2):
                    if AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2 and (AMHOT.turned_some_flush_draw_on_turn1 or AMHOT.turned_some_flush_draw_on_turn2):
                        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                            if not guy_to_right_bet_size:
                                return True, 'BET', False
                            else:
                                if not has_it_been_three_bet:
                                    return True, 'CALL', False
                    # See comment above, if just sets on both turns, still worth betting in position
                    # Separating it in case I want to add more to this in the future.
                    if AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2:
                        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                            if not guy_to_right_bet_size:
                                return True, 'BET', False

        # bot_run103 top set on both turns, BET but not 3-bet, SPR of myself and opp >= 3
        if AMHOT.turned_top_set_turn1 and AMHOT.turned_top_set_turn2:
            # Can add something here that if lots of players in the pot (you know if you compare total_pot with pot, then worth calling)
            # you have 20% equity on both boards, so maybe not, unless 4 ways?
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'BET', False
        return False, 'filler', 'filler'


    def stack_strat_on_turn(self, AMHOF, AMHOT, guy_to_right_bet_size, has_it_been_three_bet, extra_information,
                            SPR_of_table_not_including_me, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                            higest_SPR_of_other_players_in_pot, no_players_in_pot):
        """See test_suite/test_stack_strat_on_turn for all scenarios.

        Initially plan was to get all money in with these hands, but a lot of them on second thought
        better to play more passively as I am NOT nutted. I am still playing them aggro in position,
        which without this function I would just check fold, and this is NOT how I would play in real life."""
        # LEFT OFF HERE
        # bot_run25_scenario2_on_turn top_set_turn1 (special top set) nothing complete with flush and straight draw other turn
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_some_flush_draw_on_turn2 and AMHOT.turned_any_straight_draw_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turned_some_flush_draw_on_turn1 and AMHOT.turned_any_straight_draw_turn1):
            return True, 'BET', True
        
        # some set on both turns and SPR < 2.5, other scenarios played correctly in main function, so just adding this one
        if AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_nothing_completed_turn2:
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if higest_SPR_of_other_players_in_pot <= 2.5 or my_SPR_before_any_betting <= 2.5:
                    return True, 'BET', True
        
        # some set one turn, some set nut flush on completed straight board other turn
        if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_with_something_completed_turn2 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.did_straight_complete_on_turn2) or \
            (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_some_set_with_something_completed_turn1 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.did_straight_complete_on_turn1):
            # I think I would get it in if my SPR or max_SPR of those in pot is <= 2.5 ? or 2?
            # SPR is too shallow to do anything else.
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if higest_SPR_of_other_players_in_pot <= 2.5 or my_SPR_before_any_betting <= 2.5:
                    return True, 'BET', True
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                if not has_it_been_three_bet:
                    return True, 'CALL', False

        # some set one turn, top set some flush other turn, max SPR of table < 2.5
        if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_top_set_some_flush_draw_turn2) or \
            (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_top_set_some_flush_draw_turn1):
            if higest_SPR_of_other_players_in_pot <= 2.5 or my_SPR_before_any_betting <= 2.5:
                return True, 'BET', True

        # some set one turn, flush + straight draw other turn
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
                (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return True, 'CALL', False

        # some set one turn, also set on other turn but straight completed
        # Betting if I am second last or last to act as semi-bluff
        if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2) or \
            (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return True, 'CALL', False

        # test4 both turns I have some set and nut flush draw on str8 comp turn; lots of scenarios already covered by main function
        # but if 3-bet I should call but general function FOLDs
        if AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2:
            if higest_SPR_of_other_players_in_pot <= 2.5 or my_SPR_before_any_betting <= 2.5:
                return True, 'BET', True
            if guy_to_right_bet_size and has_it_been_three_bet:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    return 'CALL', False

        # test4 one turn I have some set nut flush draw on straight completed turn,
        # other turn I have top set some flush draw on straight completed turn
        # Main function plays all correct but when it is 3-bet, I should call - can restrict it to just if I am IP to bettor
        # ALSO test5 top set some flush on straight completed board on both boards.
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.top_set_some_flush_draw_straight_completed_turn2) or \
            (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.top_set_some_flush_draw_straight_completed_turn1):
            if guy_to_right_bet_size and has_it_been_three_bet:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    return True, 'CALL', False  # N.B. SPR likely to be very low on river, so just go with it if this is the case on river
            if higest_SPR_of_other_players_in_pot <= 2.5 or my_SPR_before_any_betting <= 2.5:  # NOT SURE ABOUT THIS ONE - I think okay for now, maybe do 1.5 SPR?
                return True, 'BET', True

        # test4 some set and nut flush draw on straight completed turn,
        # and other I have straight and flush draw, none is nutted necessarily
        # Bot_run41_scenario1; same nut flush draw both turns, set as well on one,and inside straight draw on the other turn.
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and (AMHOT.turned_some_straight_and_flush_draw_turn2 or AMHOT.turned_nut_flush_draw_turn2)) or \
           (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and (AMHOT.turned_some_straight_and_flush_draw_turn1 or AMHOT.turned_nut_flush_draw_turn1)):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True

        # test4 some set and ut flush draw on straight completed turn,
        # two pair with top pair and flush draw, all cases covered except SPR <= 1; get it in scenario
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_two_pair_with_top_pair_turn2 and (AMHOT.turned_some_flush_draw_on_turn2 or not AMHOT.is_flush_draw_on_turn2)) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_two_pair_with_top_pair_turn1 and (AMHOT.turned_some_flush_draw_on_turn1 or not AMHOT.is_flush_draw_on_turn1)):
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True

        # test4 some set and ut flush draw on straight completed turn,
        # two pair with top pair and straight draw other turn
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_two_pair_with_top_pair_turn2 and AMHOT.turned_any_straight_draw_turn2) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_two_pair_with_top_pair_turn1 and AMHOT.turned_any_straight_draw_turn1):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True

        # test4 some set and nut flush draw on straight completed turn,
        # other turn I have set on straight completed board
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True

        # test5 top set some flush on straight completed turn
        # other turn I have straight draw and flush draw, neither necessarily nuttes
        if (AMHOT.top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
                (AMHOT.top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
        # test5 top set some flush on straight completed turn
        # other turn I have two pair with top pair and flush draw
        # All scenarios plays right in main function except SPR <= 1
        if (AMHOT.top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_two_pair_with_top_pair_and_flush_draw_turn2) or \
            (AMHOT.top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_two_pair_with_top_pair_and_flush_draw_turn1):
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True

        # test5 top set some flush on straight completed turn
        # other turn I have two pair with top pair and straight draw
        if (AMHOT.top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_two_pair_with_top_pair_and_straight_draw_turn2) or \
            (AMHOT.top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_two_pair_with_top_pair_and_straight_draw_turn1):
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # test5 top set some flush on straight completed turn
        # other turn I have set on completed straight
        if (AMHOT.top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_some_set_with_something_completed_turn2) or \
            (AMHOT.top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_some_set_with_something_completed_turn1):
            if higest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return True, 'BET', True
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
        
        # Bot_run41_scenario1; same nut flush draw both turns, set as well on one,and inside straight draw on the other turn.
        if (AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2) and (
                AMHOT.turned_some_set_turn1 or AMHOT.turned_some_set_turn2):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet:
                    return True, 'CALL', False

        # bot_run42_scenario1 I had nut straight on flop, because second nut straight on turn, opp checked to
        # me and their SPR was 1.2; other board not completed -> BET and get it in.
        # bot_run42_scenario5
        if AMHOT.turned_second_nut_straight_turn1 and AMHOF.flopped_nut_straight_flop1 and (my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5):
            if extra_information.get('i_bet_on_flop') and not guy_to_right_bet_size:
                return True, 'BET', False

        
        return False, 'filler', False

    def analyse_action_on_turn(self, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                               AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position):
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
        # V IMP - general exploit;
        # If straight is made on turn or nut house on turn and someone bets and I am IP to them.
        # If nothing changes on the river where I have (shared) nuts on the turn, and they check to me -> BET
        # Idea is that they may be playing the other board and it changed nuts; or even on turn flush completed and I called as I have nut straight
        if (AMHOT.turned_nut_straight_turn1 and AMHOF.flopped_nut_straight_flop1) or (
                AMHOT.turned_nut_straight_turn2 and AMHOF.flopped_nut_straight_flop2) or \
                (AMHOT.turned_nut_house_turn1 and AMHOF.flopped_nut_house_on_flop1) or (
                AMHOT.turned_nut_house_turn2 and AMHOF.flopped_nut_house_on_flop2):
            if extra_information.get('opp_bet_on_flop') and pos_of_bettor_on_flop < my_position:
                if not guy_to_right_bet_size:
                    return 'BET', False


        # higest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
        # As opp's SPR could be < 1, not just my SPR.
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

        # bot_run40_scenario4 I have good equity and it check folds on turn after I was aggressor on flop
        # bot_run82_scenario3 - if we are down to 0.5 SPR either myself or opp is all in, and if we are here
        # it means I either bet on flop or called a BET, so get it in.
        if (any([hand for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)]) or
            any([hand for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)])):
            if my_SPR_before_any_betting <= 0.5 or higest_SPR_of_other_players_in_pot <= 0.5:
                return 'BET', False

        # bot_run63_scenario4, nut straight one turn and flush completed on other, if my_SPR <= 1 or opp's SPR <= 1
        # I should definitely get it in
        # bot_run70 scenario2 - why I am making SPR 1.1 instead of 1
        if hand_ratings_turn1_summary.get('shared_nuts') or hand_ratings_turn2_summary.get('shared_nuts'):
            if my_SPR_before_any_betting <= 1.1 or higest_SPR_of_other_players_in_pot <= 1.1:
                return 'BET', True

        # EXPLOIT/Semi-bluff: if heads up, I was aggressor on flop, one of the board pairs
        # checked to me on turn, SPR of both me and opp >=3 -> BET
        if no_players_in_pot == 2:
            if no_players_to_act_ahead_of_me == 0:
                if extra_information.get('i_bet_on_flop') and not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1) or \
                                (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2):
                            return 'BET', False
            # Should I EXPLOIT even OOP? -> I think so; okay if I have something strong on other turn
            else:
                if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1 and any(hand_ratings_turn2_summary.get(hand) for hand in [
                        'stronger_draw', 'current_nuts', 'shared_nuts', 'strong_backup_hand', 'made_hand_but_pot_dominated'])) or \
                        (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2 and any(hand_ratings_turn1_summary.get(hand) for hand in [
                        'stronger_draw', 'current_nuts', 'shared_nuts', 'strong_backup_hand', 'made_hand_but_pot_dominated'])):
                        return 'BET', False

        # TO DO: add here if my_SPR <= 1 or even 2 on the turn and straight made on one of the turns then just get it in??
        # Regardless of other turn.
        # Think of the scenarios on my rated hands; I would do it with quite a lot of them!
        # higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
        # if higest_SPR_of_other_players_in_pot <= 2.5:
        #     return True, 'BET', False
        turned_something_weak_turn1 = any([AMHOT.any_two_pair_in_my_hand_turn1, AMHOT.turned_some_flush_draw_on_turn1,
                                            AMHOT.turned_some_set_turn1, AMHOT.turned_any_straight_draw_turn1,
                                            AMHOT.turned_some_wrap_draw_turn1, AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn1,
                                            ])
        turned_something_weak_turn2 = any([AMHOT.any_two_pair_in_my_hand_turn2, AMHOT.turned_some_flush_draw_on_turn2,
                                            AMHOT.turned_some_set_turn2, AMHOT.turned_any_straight_draw_turn2,
                                            AMHOT.turned_some_wrap_draw_turn2, AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn2,
                                            ])
        if hand_ratings_turn1_summary.get('absolute_nuts') or hand_ratings_turn2_summary.get('absolute_nuts'):
            return 'BET', True
        
        # I have nut straight on both turns
        if hand_ratings_turn1_summary.get('shared_nuts') and hand_ratings_turn2_summary.get('shared_nuts'):
            return 'BET', True
        
        # helper, if I hit anything in hand_ratings_board1 or hand_ratings_board2
        hit_anything_hand_ratings_turn1 = True if any([hand for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)]) else False
        hit_anything_hand_ratings_turn2 = True if any([hand for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)]) else False

        # stack strat on turn - where plan if for stacks to go in.
        stack_strat_cond_met, action_on_turn, check_raise = self.stack_strat_on_turn(AMHOF, AMHOT, guy_to_right_bet_size,
                                                                                     has_it_been_three_bet,
                                                                                     extra_information, SPR_of_table_not_including_me,
                                                                                     my_SPR_before_any_betting,
                                                                                     no_players_to_act_ahead_of_me,
                                                                                     higest_SPR_of_other_players_in_pot,
                                                                                     no_players_in_pot)
        if stack_strat_cond_met:
            return action_on_turn, check_raise

        # bot_run78_scenario1 if it was checked on flop and I had 10+ high flush and it is 3-ways, bet on turn no matter what
        # and if it is more than 3-ways do this only with second nut flush on flop
        # fold to any resistance
        # SEMI bluff:
        if extra_information.get('checked_on_flop') and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
            if AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_nut_flush_above_ten_turn1:
                if no_players_in_pot <= 3 and not guy_to_right_bet_size:
                    return 'BET', False
                elif no_players_in_pot > 3 and not guy_to_right_bet_size and AMHOT.turned_second_nut_flush_turn1:
                    return 'BET', False
            if AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_nut_flush_above_ten_turn2:
                if no_players_in_pot <= 3 and not guy_to_right_bet_size:
                    return 'BET', False
                elif no_players_in_pot > 3 and not guy_to_right_bet_size and AMHOT.turned_second_nut_flush_turn2:
                    return 'BET', False

        # if board pairs, very binary so treat it separately;
        if AMHOT.did_board_pair_on_turn1 or AMHOT.did_board_pair_on_turn2:
            return self.board_paired_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                             hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                                             turned_something_weak_turn1, turned_something_weak_turn2, am_i_in_position_to_bettor, higest_SPR_of_other_players_in_pot)
        # if flush completes, very binary so treat it separately;
        if AMHOT.did_flush_completed_on_turn1 or AMHOT.did_flush_completed_on_turn2:
            return self.flush_completed_on_turn_play(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                     hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                     hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                     my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, SPR_of_table_not_including_me,
                                                     higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor)
        # Treat top set nothing complete separately
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            return self.turned_top_set_nothing_completed_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                                   hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                                   my_SPR_before_any_betting, no_players_in_pot, SPR_of_table_not_including_me,
                                                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor)
        # Treat Straight completed on turn separately
        if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
            return self.turned_nut_straight_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                      hand_ratings_turn2_summary, hit_anything_hand_ratings_turn1, hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                      my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, am_i_in_position_to_bettor,
                                                      higest_SPR_of_other_players_in_pot)

        # Treat straight completing on turn separately (I may not have NUT straight, if I did it would go into function above)
        if AMHOT.did_straight_complete_on_turn1 or AMHOT.did_straight_complete_on_turn2:
            straight_cond_met, action_on_turn, check_raise = self.straight_completed_on_turn_analysis(no_players_to_act_ahead_of_me, extra_information,
                                                            guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                            hand_ratings_turn2_summary, hit_anything_hand_ratings_turn1,
                                                            hit_anything_hand_ratings_turn2, AMHOF, AMHOT, my_SPR,
                                                            my_SPR_before_any_betting, no_players_in_pot,
                                                            has_it_been_three_bet, am_i_in_position_to_bettor,
                                                            higest_SPR_of_other_players_in_pot)
            if straight_cond_met:
                return action_on_turn, check_raise


        # Bot_run25_scenario3_turn_nut_wrap_both_flops_on_any_board_SPR_before_bet_greater_than4_last_to_act_call
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2:
            if not has_it_been_three_bet and no_players_to_act_ahead_of_me == 0:
                if my_SPR_before_any_betting >= 3.5 and higest_SPR_of_other_players_in_pot >= 3.5:
                    return True, 'CALL', False
        
        # Special cases
        # bot_run28_scenario3 inside straight draw nut flush draw turn1, wrap on rainbow turn2 ob
        if (AMHOT.turned_nut_flush_draw_inside_straight_draw_turn1 and AMHOT.turned_some_wrap_draw_turn2 and AMHOT.turn2_rainbow) or \
            (AMHOT.turned_nut_flush_draw_inside_straight_draw_turn2 and AMHOT.turned_some_wrap_draw_turn1 and AMHOT.turn1_rainbow):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                        return 'Call', False

        # bot_run47_scenario2 nut flush draw both turns, and it was only bet, and SPR >= 4 for me and Opponents
        if AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2:
            if my_SPR_before_any_betting >= 4 and higest_SPR_of_other_players_in_pot >= 4:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        
        ##########################
        # BELOW are all hands where both turns are **NOT** completed, or they would be covered above
        ##########################
        # OPPONENT WAS AGGRESSOR ON FLOP
        if extra_information.get('opp_bet_on_flop'):
            # strong but not nutted made hand + strong draw
            if (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                    (hand_ratings_turn2_summary.get('strong_backup_hand') and hand_ratings_turn1_summary.get('stronger_draw')) or \
                    (hand_ratings_turn1_summary.get('stronger_draw') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                    (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('strong_backup_hand')):

                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                            return 'BET', False
                        # FOLD to 3-bet, there are better spots.
                        if not has_it_been_three_bet:
                            return 'CALL', False
                else:
                    if not guy_to_right_bet_size:
                        # hands aren't nutted, I initially had this as BET, but better in long run to
                        # check it through or check call a bet. Because when opp bets odds ae that they have something strong.
                        return 'CALL', False
                    else:
                        if not has_it_been_three_bet:
                            # NOt sure about this one, I would think that unless I can hit nuts (stronger_draw) on turn maybe fold.
                            # otherwise continue with caution
                            return 'CALL', False

        # I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            # strong but not nutted made hand + strong draw
            if (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                    (hand_ratings_turn2_summary.get('strong_backup_hand') and hand_ratings_turn1_summary.get('stronger_draw')) or \
                    (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('strong_backup_hand')):
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # FOLD to 3-bet, there are better spots I believe.
                        if not has_it_been_three_bet:
                            return 'CALL', False
                else:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

            # stronger draw both hands
            if hand_ratings_turn1_summary.get('stronger_draw') and hand_ratings_turn2_summary.get('stronger_draw'):
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # Even if 3-bet I would call 2 monster draws.
                        # Could change this later with one card to come, restrict this to certain SPR's
                        return 'CALL', False

            # bot_run47_scenario6 I was aggressor on flop, some straight on nut flush draw flop, nothing changed on turn
            # on other flop straight completed on turn I have top set.
            if (AMHOF.flopped_some_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop2 == 'top' and not AMHOT.did_flush_completed_on_turn2) or \
                    (AMHOF.flopped_some_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop1 == 'top' and not AMHOT.did_flush_completed_on_turn1):
                if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                    if higest_SPR_of_other_players_in_pot <= 1.2 or my_SPR_before_any_betting <= 1.2:
                        return 'BET', False

            # Follow on from case above, I cover scenario where SPR is higher, I would want to continue if I have top set any flush draw
            # on the other board where I don't have the straight! Otherwise I am happy to check and take a free card, or call a BET
            # if I have the top set and some flush draw
            if (AMHOF.flopped_some_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop2 == 'top' and AMHOT.turned_some_flush_draw_on_turn2) or \
                    (AMHOF.flopped_some_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop1 == 'top' and not AMHOT.turned_some_flush_draw_on_turn1):
                # N.B. on other board straight is completed, because if not we would be in function where I have top set nothing completed!
                if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        if no_players_to_act_ahead_of_me == 0:
                            return 'BET', False
                    else:
                        # fold to 3-bet? I don't think so I have a lot of equity.
                        return 'CALL', False

            # SEMI BLUFF
            # bot_run42 scenario3 I flopped set on a closed straight completed board, and was aggressor on flop
            # nothing completed on other turn from flop
            if AMHOF.flopped_set_flop1_completing_closed_straight_flop2:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                        if not guy_to_right_bet_size:
                            if AMHOT.nothing_completed_turn1 or (not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2):
                                return 'BET', False
                        else:
                            if not guy_to_right_bet_size:
                                if AMHOT.nothing_completed_turn1 and (not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2):
                                    return 'BET', False

            if AMHOF.flopped_set_flop2_completing_closed_straight_flop1:
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                    if not guy_to_right_bet_size:
                        if AMHOT.nothing_completed_turn2 or (not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                            return 'BET', False
                else:
                    if not guy_to_right_bet_size:
                        if AMHOT.nothing_completed_turn2 and (not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                            return 'BET', False

        # bot_run97 scenario1 I was aggressor on flop, I have nut wrap both flos
        # nothing completed on turn I still have nut wrap both flops, but have set on turn
        # Opp bets into me, I should call if I am IP or OOP if SPR >= 2
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and (AMHOT.turned_some_set_turn1 or AMHOT.turned_some_set_turn2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
        # similar to above if SPR is high, and at least one turn is rainbow and I have nut wrap on both turns
        # And crucially I am in position (not sure this is crucial actually unless im planning to bluff?) -> CALL
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and (AMHOT.turn1_rainbow or AMHOT.turn2_rainbow):
            if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # I hit nothing strong enough, check/fold
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False
