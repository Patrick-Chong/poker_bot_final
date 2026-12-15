import logging

logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class AnalyseTurnDecision:

    def __init__(self, guy_to_right_bet_size,pot_size,
                 my_position, num_list, suit_list, big_blind):

        self.guy_to_right_bet_size = guy_to_right_bet_size
        self.pot_size = pot_size
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list
        self.big_blind = big_blind

    def turned_nut_house_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary,
                                   hand_ratings_turn2_summary, hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                   my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor):

        # We are in this function because I have nut house on at least one board
        if my_SPR_before_any_betting <= 2 or higest_SPR_of_other_players_in_pot <= 2:
            return 'BET', True

        # new_bot_run14_scenario2 I have nut house one turn; non-paired card on other board too.
        # both turns paired and were not paired on the flop,
        # on other flop I have overpair, or straight draw or flush draw; anything really.
        if (AMHOT.turned_nut_house_turn1 and AMHOT.turn1_nums[2] in AMHOT.turn2_nums and (
                AMHOT.turned_flush_on_board_paired_turn2 or AMHOT.turned_overpair_to_any_turn2
                or AMHOT.turned_straight_on_board_paired_turn2)) or \
                (AMHOT.turned_nut_house_turn2 and AMHOT.turn2_nums[2] in AMHOT.turn1_nums and
                 (AMHOT.turned_flush_on_board_paired_turn1 or AMHOT.turned_overpair_to_any_turn1
                  or AMHOT.turned_straight_on_board_paired_turn1)):
            if not AMHOF.is_board_paired_on_flop1 and not AMHOF.is_board_paired_on_flop2:
                # TODO: consider changing later, but I think okay for now
                return 'BET', False

        # I have nut house one turn and something rated on other
        if (AMHOT.turned_nut_house_turn1 and any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                                 hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                                                 hand_ratings_turn2_summary.get('stronger_draw'),
                                                 hand_ratings_turn2_summary.get('shared_nuts')])) or \
                (AMHOT.turned_nut_house_turn2 and any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                                       hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                                                       hand_ratings_turn1_summary.get('stronger_draw'),
                                                       hand_ratings_turn1_summary.get('shared_nuts')])):
            #TODO: consider splitting out stronger draw if I am IP and bet into me?
            # Or to play like this in here? - why get it in? hmmm come back, this is okay for now
            return 'BET', True  # bet get it in

        # I have nut house one turn and weak draw on other
        if (AMHOT.turned_nut_house_turn1 and hand_ratings_turn2_summary.get('weaker_draw')) or \
                (AMHOT.turned_nut_house_turn2 and hand_ratings_turn1_summary.get('weaker_draw')):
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
            # Here be careful, I would fold to three-bet, what are ppl three-betting?? only the nuts + sth strong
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
        if ((AMHOT.turned_nut_house_turn1 and not AMHOF.flopped_nut_house_on_flop1) or
                (AMHOT.turned_nut_house_turn2 and not AMHOF.flopped_nut_house_on_flop2)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # even 3-bet I am calling
                # TODO: If it has been three-bet and I have nothing on other board, fold? or check flop action to decide
                return 'CALL', False


        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def board_paired_on_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary,
                             hand_ratings_turn2_summary, hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF,
                             AMHOT, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                             turned_something_weak_turn1, turned_something_weak_turn2, am_i_in_position_to_bettor, lowest_SPR_of_other_players_in_pot,
                             higest_SPR_of_other_players_in_pot, highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                             SPR_of_table_not_including_me, in_position, chips_detection, my_position):

        """
        Note the best hand I have in this function is mediocre like trips, underhouse, second/third nut house.
        If I had any of the nutted houses, it is dealt with before this function overhouse, quads, etc.
        """

        # N.B. in app.py on_turn analysis I have generic if SPRs <= 1 and I have anything rated and I was aggressor on flop -> BET
        if extra_information.get('checked_on_flop') and (my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1):
            # made_hand_but_pot_dominated contains all weaker houses
            if hand_ratings_turn1_summary.get('made_hand_but_pot_dominated') or hand_ratings_turn2_summary.get('made_hand_but_pot_dominated') or \
                AMHOT.turned_trips_tcp_with_overcards_turn1 or AMHOT.turned_trips_tcp_with_overcards_turn2:
                # See further down for trips analysis, I do cover low SPR
                return 'BET', False

        # V IMP dr1_scenario8 flop not paired, turn paired top card and I have second nut house
        # other board straight was completed on the flop (paired on the turn, but doesn't matter as much)
        # Opp has SPR 1.15, they BET and I am FOLDING, not good should defo call off ; they were aggressor on flop
        # TODO: not adding that flop straight was completed on other board, can add later
        if (not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_second_nut_house_turn2) or \
                (not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_second_nut_house_turn1):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False  # SPR too shallow to do anything else

        # Treat nut house separately (top card paired***)
        if AMHOT.turned_nut_house_turn1 or AMHOT.turned_nut_house_turn2:
            return self.turned_nut_house_on_a_turn(no_players_to_act_ahead_of_me, extra_information,
                                                   guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                   hand_ratings_turn2_summary,
                                                   hit_anything_rated_turn1,
                                                   hit_anything_rated_turn2,
                                                   AMHOF, AMHOT, my_SPR_before_any_betting,
                                                   no_players_in_pot,
                                                   has_it_been_three_bet, higest_SPR_of_other_players_in_pot,
                                                   am_i_in_position_to_bettor)

        ####### REST OF SCENARIOS BELOW DEAL WITH PLAYING TRIPS#####

        # bot_run28 scenario6 turned_trips on both turns, I was aggressor on flop
        # bot_run28 scenario9, same as above
        if AMHOT.turned_trips_turn1 and AMHOT.turned_trips_turn2:
            if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:  # TODO: if both top card paired, and I have lots of outs -> CALL but not many scenarios I rmb
                        # TODO: only continue if I have outs?? likely opp has house on one turn at least
                        return 'CALL', False
            # TODO: if opp bet on flop and one of the top cards paired, defo continue I reckon

        # bot_run25_scenario5_trips_non_shared
        # I have NON-SHARED TRIPS top card paired one turn and something rated or low SPR on other turn -> BET
        # TODO: should check flush isn't completed (though board is paired) bot_run20_recent_scenario4
        # TODO: come back after looking at above two scenarios
        if (AMHOT.turned_trips_non_shared_tcp_turn1 and (any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2 or
                                                               my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5)) or \
            (AMHOT.turned_trips_non_shared_tcp_turn2 and (any([hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary]) or turned_something_weak_turn1 or
                                                               my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5)):
            # VERY MUCH SEMI-BLUFFING
            if in_position:
                if my_SPR_before_any_betting >= 12 and not guy_to_right_bet_size:
                    return 'BET', False
            else:
                if extra_information.get('checked_on_flop'):
                    if my_SPR_before_any_betting >= 12 and not guy_to_right_bet_size:
                        return 'BET', False

        # SIMILAR to above but other turn also paired (bcp)
        # old_bot_run7_scenario8;
        # trips tcp non-shared and other board is bcp with my trips card on it too of course
        if (AMHOT.turned_trips_non_shared_tcp_turn1 and AMHOT.did_board_pair_on_turn2) or \
                (AMHOT.turned_trips_non_shared_tcp_turn2 and AMHOT.did_board_pair_on_turn1):
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0 and my_SPR_before_any_betting >= 2:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # Wasn't part of the scenario but how I would/should play I think if more players in pot
            if in_position and my_SPR_before_any_betting >= 4:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Opponent bets on flop then checks on turn, we are 3-way.
        # TODO: see new_bot_run21_scenario1 where it went through this code and BET when I prefer a CALL.
        # LATER added old_bot_run5_scenario11; and then added the fact that straight was on flop that then paired on turn
        # which is quite important; without this, I should be drawing to some nuts, e.g. trips tcp because the guy
        # last to act (we are 3-ways) could have overhouse!
        # I am IP
        if in_position:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    # SEMI-BLUFFING
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            (AMHOT.nothing_completed_turn2 or hit_anything_rated_turn2):
                        if no_players_in_pot <= 3 and not extra_information.get('opp_bet_on_flop') and higest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                            # TODO: later add that if opp who BET on flop checked on turn, SPR >=3 definitely BET!!! and fold to any raise ofc
                            return 'BET', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            (AMHOT.nothing_completed_turn1 or hit_anything_rated_turn1):
                        if no_players_in_pot <= 3 and not extra_information.get('opp_bet_on_flop') and higest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                            return 'BET', False
                    # Equity betting/semi-bluffing
                    # TODO: consider taking free card? REMEMBER BET WITH A 1 OR 3, AND CHECK WITH 2.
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
                    # new_bot_run_scenario3 SPR high it was checked on the flop
                    # on the turn I have nut house with overhouse avail which was there on the flop.
                    # Other turn I have nut house; BET / three-bet, and see what happens,
                    # TODO; only thing is whther someone is taking with overhouse, but then I reckon it's just a cooler
                    #  CONSIDER ADDING IF FLOP WAS PAIRED TO GO AGGRO, OTHERWISE TO PLAY MORE PASSIVE
                    if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and AMHOT.turned_nut_straight_turn2) or \
                        (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and AMHOT.turned_nut_straight_turn1):
                        if not has_it_been_three_bet:
                            return 'BET', False
                        # See TODO comment above, I reckon get it in, if they have overhouse it's just a cooler since I'm blocking overhouse
                        # else:
                        #     return 'CALL', False

                    # IF SOMEONE BETS AND ONE BOARD IS PAIRED YOU KNOW THEY LIKELY HAVE SOMETHING ON THAT BOARD.
                    # SO BE CAREFUL, YOU ARE BLUFF CATCHING 99% OF THE TIME!
                    # SO IF SOMEONE BETS AND SHOWS INTEREST, ONLY PLAY NUTTED HANDS THAT DOMINATES OPP WHEN BOARD PAIRED
                    # I removed 'stronger_draw' from below next 3 batches, remove it from my physical notes too
                    # I HAVE TRIPS OR WEAKER HOUSE WITH SOMETHING DECENT ON OTHER BOARD
                    if (AMHOT.turned_trips_turn1 or AMHOT.turned_underhouse_turn1 or AMHOT.turned_weak_house_turn1) and \
                            any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                 hand_ratings_turn2_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_turn2_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                            return 'BET', False
                        if extra_information.get('checked_on_flop'):
                            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                                # If not in position and facing a BET, fold? unless heads up
                                return 'CALL', False
                            if guy_to_right_bet_size and no_players_in_pot == 2:
                                return 'CALL', False
                    if (AMHOT.turned_trips_turn2 or AMHOT.turned_underhouse_turn2 or AMHOT.turned_weak_house_turn2) and \
                            any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                 hand_ratings_turn1_summary.get('made_hand_but_pot_dominated'),
                                 hand_ratings_turn1_summary.get('shared_nuts')]):
                        if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                            return 'BET', False
                        if extra_information.get('checked_on_flop'):
                            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                                # If not in position and facing a BET, fold? unless heads up
                                return 'CALL', False
                            if guy_to_right_bet_size and no_players_in_pot == 2:
                                return 'CALL', False
        # I am OOP
        else:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if guy_to_right_bet_size:
                    # bot_run119_scenario2_85 trips four or more overs, and top set nothing completed on other turn
                    # and either no aggressor or I was aggressor on flop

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

        # Same as above trips, tcp with 3 or more overs and nut straight
        # OR just trips tcp and nut straight
        # dr1_scenario1 in this case I have 4 over and was aggressor on flop
        if (AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 and AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2) or \
                (AMHOT.AKQJ10_nut_straight_in_my_hand_turn2 and AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1):
            if AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_nut_flush_draw_turn2:
                # bot_run20_recent_scenario2 ; I have 4 overs tbf, but it's okay with 3 I should still go in.
                return 'BET', False
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    return 'CALL', False
            # opp bet on flop
            else:
                # I am IP
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
                # I am OOP
                # TODO: fold to 3-bet? don't think I would tbf
                if guy_to_right_bet_size:
                    return 'CALL', False

        # Another corollary from above scenario; I have just trips from flop not necessarily any overs
        # But have nut straight on other turn, and was aggressor on flop
        # SEMI-bluff
        if (AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 and AMHOT.turned_trips_turn2) or \
                (AMHOT.AKQJ10_nut_straight_in_my_hand_turn2 and AMHOT.turned_trips_turn1):
            # if I was not aggressor on flop, DO NOT bet here, take the free card; your trips could be dead
            if extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Another corollary from above scenario; we are heads up, I am IP, and opp is betting
        # As long as I have nut straight, keep calling, if I have trips on other board.
        # Some opp may be betting with just straight
        # TODO: check on river too that if heads up I am calling down a BET
        if (AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 and AMHOT.turned_trips_turn2) or \
                (AMHOT.AKQJ10_nut_straight_in_my_hand_turn2 and AMHOT.turned_trips_turn1):
            if no_players_to_act_ahead_of_me == 0 and no_players_in_pot == 2:
                if guy_to_right_bet_size:
                    return 'CALL', False

        # SAME AS ABOVE CASE, BUT I HAVE NOTHING rated ON THE OTHER TURN
        # bot_run13_scenario3_turned_nut_house_overhouse_avail_checked_on_flop
        # bot_run13_scenario2_both_boards_paired_nut_house_with_overhouse_avail_and_noth_on_ob
        # LATER added: old_bot_run5_scenario13; house with overhouse avail checked on flop, other turn I have flush draw above 10 and
        if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and AMHOT.nothing_completed_turn2) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and AMHOT.nothing_completed_turn1):
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    if in_position:
                        return 'BET', False
                    # else:
                    #     # Careful here, bluff catcher; I would call both IP or OOP since unlikely someone has overhouse,
                    #     # since no bet on flop, or I was aggressor on flop
                    #     # Opp not betting top set on the flop?
                    #     if not has_it_been_three_bet and am_i_in_position_to_bettor:
                    #         return 'CALL', False
                # If I am not in position, take the free card; if I have nothing on other board, this is dangerous, I can get scooped!
                # TODO: add if multi-way also consider folding
                else:
                    if am_i_in_position_to_bettor and guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # Turned any weak house
        # snips2_scenario1
        if AMHOT.turned_weak_house_turn1 or AMHOT.turned_weak_house_turn2:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            # As per above, consider folding; this is not in line with playing equity hands!
                            return 'CALL', False

        # bot_run12_scenario2 second nut house with something weak on other turn
        if extra_information.get('checked_on_flop'):
            # turn1
            if AMHOF.flopped_trips_tcp_flop1 and AMHOT.turned_second_nut_house_turn1 and AMHOF.flop1_nums[2] == AMHOT.turn1_nums[2]:  # i.e. a lowest non-paired card hit on the turn
                # new_bot_run16_scenario6; other board I have made flush above 10 since flop
                if AMHOT.turned_flush_above_ten_turn2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # new_bot_run12 see above
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2:
                            if not has_it_been_three_bet:
                                return 'CALL', False
                else:
                    # Since OOP play more passively
                    # TODO: consider folding; you would check raise if you had nut house; I say this because of balance let opp BET
                    if guy_to_right_bet_size:
                        if any([hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary]) or turned_something_weak_turn2:
                            if not has_it_been_three_bet:
                                return 'CALL', False
            # turn2
            if AMHOF.flopped_trips_tcp_flop2 and AMHOT.turned_second_nut_house_turn2 and AMHOF.flop2_nums[2] == AMHOT.turn2_nums[2]:
                # new_bot_run16_scenario6; other board I have made flush above 10 since flop
                if AMHOT.turned_flush_above_ten_turn1:
                    if not guy_to_right_bet_size:
                        return 'BET'
                if in_position:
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
        # drec1_turn scenario1 - very similar to directly above
        # was checked on flop, I am in first position; had trips on flop and second nut house on turn low card paired
        # other turn higher than 10 flush made on flop - if other board not completed or I have something rated also BET out
        # it was 4 handed including myself; lets make this the cut-off I dont want to do this when full ring table
        # Full-ring I prefer being second last or last to act on the turn and then betting, you have more control.
        # TODO: reminder to write a continuation for this on the river.
        if extra_information.get('checked_on_flop'):
            if ((AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_flush_above_ten_flop1) or any([
                hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary])) and AMHOT.turned_weak_house_turn2 and AMHOF.high_or_low_paired_board_flop2=='low':
                if not guy_to_right_bet_size and no_players_in_pot <= 4:
                    return 'BET', False
            if ((AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_flush_above_ten_flop2) or any([
                hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary])) and AMHOT.turned_weak_house_turn1 and AMHOF.high_or_low_paired_board_flop1=='low':
                if not guy_to_right_bet_size and no_players_in_pot <= 4:
                    return 'BET', False

        # bot_run23 scenario1 I have trips tcp on FLOP, and hit nut house with over-house on turn.
        # THIS IS THE NUTS 99% of the time, if I have anything on other board, or other board not completed-> BET get it in
        # (N.B. THIS IS THE NUTS BECAUSE THERE WAS TRIPS TOP CARD PAIRED ON FLOP! - THINK ABOUT IT)
        # N.B. someone Betting on flop is important myself or opp, because what I want to avoid is someone having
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
                        if in_position:
                            return 'BET', False
                        else:
                            # I have nothing on other turn, check and call or bet on river
                            return 'CALL', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                        # If it has been 3-bet, I think just fold, since I don't have anything on other turn
                        # And likely other guy has nut house too
                        # TODO: N.B. if I bet 1 and opp raises or 3 or 4 and one of us is all in for example, I would go with it.
                else:
                    if in_position:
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
                        if in_position:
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
                    if in_position:
                        if not guy_to_right_bet_size:
                                return 'BET', False

        # new_bot_run9_2_scenario3 similar to above but instead of trips I have some set, and
        # same as above I have nut house with over-house avail.
        # I was aggressor on the flop (with top set)
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and AMHOT.turned_some_set_turn2) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and AMHOT.turned_some_set_turn1):
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', True
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # bot_run73 hit second nut house (tcp), other turn was completed from flop (flush completed)
        # checked on flop. I am OOP. I should BET and fold to any raise.
        # And check call a BET on the river
        if extra_information.get('checked_on_flop'):
            if (AMHOF.is_flush_completed_on_flop1 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_second_nut_house_turn2) or \
                    (AMHOF.is_flush_completed_on_flop2 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_second_nut_house_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor and not has_it_been_three_bet:
                        # If I hit some flush, worth continuing if I am IP to bettor (and no one else called inbetween?)
                        if (AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_some_flush_turn1) or (AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_some_flush_turn2):
                            return 'CALL', False

        # SIMILAR TO ABOVE; but other turn I have something rated or blockers to nut straight
        # new_bot_run30 scenario3; checked on flop, full ring (4 ways in this case), checked to me on turn, I am OOP
        # turned second nut house, other turn I have nut flush draw on straight completed turn, but crucially 3 (can code 2) of the same nums accounted for
        # TODO: add more to having something on non-paired turn?
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_second_nut_house_turn1 and (
                    any(hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary) or AMHOT.three_same_num_straight_blockers_accounted_for_turn2)) or \
                (AMHOT.turned_second_nut_house_turn2 and (
                    any(hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary) or AMHOT.three_same_num_straight_blockers_accounted_for_turn1)):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False

        ######################
        # semi-bluffs
        ######################

        # bot_run23_recent_scenario4 checked on flop, I hit trips on turn (non-tcp),
        # and have nut open-ended straight draw on rainbow flop IP or OOP, if non-rainbow then IP
        # if top two pair above ten
        # N.B. GENERAL NOTE - I much prefer to be the aggressor rather than the caller, so if someone bet before, FOLD I think.
        # There are better spots.
        if extra_information.get('checked_on_flop'):
            if AMHOT.turned_trips_turn1 and AMHOT.turn1_nums[0] != AMHOT.turn1_nums[1]:
                if AMHOT.turned_nut_straight_draw_turn2 or AMHOT.turned_top_two_pair_above_ten_turn2:
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                    else:
                        if AMHOF.rainbow_flop2:
                            if not guy_to_right_bet_size:
                                return 'BET', False
            if AMHOT.turned_trips_turn2 and AMHOT.turn2_nums[0] != AMHOT.turn2_nums[1]:
                if AMHOT.turned_nut_straight_draw_turn1 or AMHOT.turned_top_two_pair_above_ten_turn1:
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                    else:
                        if AMHOF.rainbow_flop1:
                            if not guy_to_right_bet_size:
                                return 'BET', False

        # General SEMI bluff; one board paired where I have nothing but have something decent on other turn,
        # like a strong draw or something made strong
        # As usual I would SEMI-bluff if at most 3 players in pot, and I am second last or last to act
        # Also I would prefer if board is lower card paired, added.
        if (AMHOT.did_board_pair_on_turn1 and any(AMHOT.turn1_nums.count(AMHOT.turn1_nums.count(card)) >= 2 for card in AMHOT.turn1_nums if card != AMHOT.turn1_nums[0]) and
                                              any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                                   hand_ratings_turn2_summary.get('stronger_draw'),
                                                   hand_ratings_turn2_summary.get('current_nuts'),
                                                   hand_ratings_turn2_summary.get('shared_nuts')])) or \
            (AMHOT.did_board_pair_on_turn2 and any(AMHOT.turn2_nums.count(AMHOT.turn2_nums.count(card)) >= 2 for card in AMHOT.turn2_nums if card != AMHOT.turn2_nums[0]) and
                                               any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                                    hand_ratings_turn1_summary.get('stronger_draw'),
                                                    hand_ratings_turn1_summary.get('current_nuts'),
                                                    hand_ratings_turn1_summary.get('shared_nuts')])):
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3:
                    if (higest_SPR_of_other_players_in_pot >= 4 and my_SPR_before_any_betting >= 4) or (
                            higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                        # I want to be in position in case someone calls, then easier decision on the river.
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # bot_run113 continuation from the flop
        if AMHOF.house_bcp_not_shared_flop1 or AMHOF.house_bcp_not_shared_flop2:
            if in_position:
                # Only bet in position, because is someone calls, not clear what to do on river
                if not guy_to_right_bet_size:
                    return 'BET', False
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False

        # new_bot_run8_scenario1; similar to above but I have trips bcp not shared
        # I was aggressor on flop, it is heads up and I am OOP;
        # Other flop non-obv straight completed (in code say anything completed)
        if extra_information.get('i_bet_on_flop') and no_players_in_pot == 2:
            if (AMHOT.turned_trips_non_shared_non_tcp_turn1 and AMHOF.nothing_completed_flop2 and (
                    AMHOT.did_straight_complete_on_turn2 or AMHOT.did_board_pair_on_turn2 or AMHOT.did_flush_completed_on_turn2)) or \
                (AMHOT.turned_trips_non_shared_non_tcp_turn2 and AMHOF.nothing_completed_flop1 and (
                    AMHOT.did_straight_complete_on_turn1 or AMHOT.did_board_pair_on_turn1 or AMHOT.did_flush_completed_on_turn1)):
                if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # bot_run111_scenario2 hit second nut flush on turn, and trips on other turn
        # TODO: add what type of trips, do I have any nutted outs, tcp or bcp?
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
                # TODO: add here if SPR is awkward where dollar value is big and all in by river, better to fold.
                # Especially if I am OOP, because 99% opp will bet on river
                if extra_information.get('checked_on_flop'):
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        # calling down, my hand is too strong to fold
                        return 'CALL', False

        # SIMILAR to above but more of a SEMI-BLUFF as I don't have trips
        # But on turn a high A or K hit on the board paired turn and I have that A or K in my hand
        # And I had second nut flush made from flop and still have it on turn and checked through on flop
        if extra_information.get('checked_on_flop'):
            if (AMHOF.flopped_second_nut_flush_flop1 and AMHOT.turned_second_nut_flush_turn1 and AMHOT.turn2_nums[0] in (13, 14) and
                AMHOT.turn2_nums[0] not in AMHOF.flop2_nums and AMHOT.turn2_nums[0] in self.num_list and not AMHOT.board_pair_top_card_turn2) or \
                (AMHOF.flopped_second_nut_flush_flop2 and AMHOT.turned_second_nut_flush_turn2 and AMHOT.turn1_nums[0] in (13, 14) and
                AMHOT.turn1_nums[0] not in AMHOF.flop1_nums and AMHOT.turn1_nums[0] in self.num_list and not AMHOT.board_pair_top_card_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Trips with 3/4 overs and top set noth completed other turn
        if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_nothing_completed_turn2) or \
                (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_nothing_completed_turn1):
            if guy_to_right_bet_size and am_i_in_position_to_bettor:
                return 'CALL', False
            else:
                # TODO: Consider splitting this out into more scenarios; like who was aggressor on flop, was board paired on flop, etc.
                # Can't go wrong with just betting for now.
                return 'BET', False

        # bot_run110 I bet on flop with top set and nut flush draw on other flop, nothing completed on either flops
        # turn other board paired and I still have top set nothing completed on one turn, BET if short-handed IP
        # N.B. this is a semi-bluff, but odds are pp does not have house.
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2)) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1)):
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                # Add here if I bet and someone raises and SPR <= 2 or 2.5 then go with it
                # TODO: check that above is covered, I believe it is; in app.py if someone 'min' raises

        # new_bot_run23_scenario4; two or more players in pot with >= 3 SPR including me too
        # I have top set on turn that is not completed. Worth calling
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            if [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                if lowest_spr_of_bettors_and_callers >= 3 and my_SPR_before_any_betting >= 3:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # SEMI-bluff calling with equity
        # new_bot_run30_scenario4;  on turn heads up I am in position to bettor
        # I turned top set nothing completed one flop, other turn top pair paired
        # And non-paired card is <= 7, i.e. so likely to change on river
        if (AMHOT.board_pair_top_card_turn1 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turn1_nums[2] <= 7 and AMHOT.turned_top_set_nothing_completed_turn2) or \
                (AMHOT.board_pair_top_card_turn2 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turn2_nums[2] <= 7 and AMHOT.turned_top_set_nothing_completed_turn1):
            if no_players_in_pot == 2:
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        if my_SPR_before_any_betting >= 3.5:
                            return 'CALL', False
                else:
                    if in_position:
                        return 'BET', False
            # multi-way
            if no_players_to_act_ahead_of_me == 0:
                if guy_to_right_bet_size and [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                    if not has_it_been_three_bet:
                        if my_SPR_before_any_betting >= 3.5:
                            return 'CALL', False
                # SEMI-BLUFF
                if not guy_to_right_bet_size and extra_information.get('checked_on_flop'):
                    return 'BET', False


        # bot_run119_scenario2 checked on flop I have trips tcp on one turn
        # other turn I have top set with flush draw (code without flush draw too) where straight is completed.
        # Still a draw on both, only bet IP, ow take free card
        # TODO: add some SPR consideration for both scenarios below, where I would go all in? like 2/2.5?
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_some_flush_draw_turn2) or \
                    (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_some_flush_draw_turn1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                        else:
                            # if it's been three bet, and SPR higher, need to have outs on trips board so
                            # I am playing equity
                            if AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 or AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2:
                                return 'CALL', False
            # Same as above but I do not have flush draw on straight completed turn, only set
            if (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.turned_top_set_turn2) or \
                    (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2 and AMHOT.turned_top_set_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # if I have top set and no straight completed, go ALL IN;
                    # TODO: add more consideration, I am still drawing on trips board, when someone could have house!
                    if not AMHOT.did_straight_complete_on_turn1 and not AMHOT.did_straight_complete_on_turn2:
                        # If I call here river consideration is awkward, consider changing later to call
                        return 'BET', False
                    # Here the straight is completed on the turn I have top set:
                    # Only call if it has not been 3-bet otherwise likely someone has house
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run103_scenario3 continuation from where I semi-bluff flop, on turn I still have trips or house and
        # any straight on other board, I am IP checked to me -> BET
        # N.B. made_hand_but_pot_dominated covers all the smaller houses ONLY!
        if extra_information.get('i_bet_on_flop'):
            if in_position:
                if ((hand_ratings_turn1_summary.get('made_hand_but_pot_dominated') or AMHOT.turned_trips_turn1) and AMHOT.turned_some_straight_turn2) or \
                        ((hand_ratings_turn2_summary.get('made_hand_but_pot_dominated') or AMHOT.turned_trips_turn2) and AMHOT.turned_some_straight_turn1):
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # General semi-bluff where checked on flop /I bet and turn nums paired that is not top card
        # TODO: add if opp bets on flop and checked on turn and I am in position to them -> BET
        # And OTHER board either not much draws OR very draw heavy; latter board is scary and opp won't continue unless they have something
        # On the paired board, and former is hard to have things if it was checked on flop
        # Make it so that OTHER board has either two flush draws / or it is rainbow non-completed or paired too
        # If board pair other board, make it so that it is 'locked', i.e. paired and non paired card is above 10
        # test_bot_run_scenario4 it worked!
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if any(AMHOT.turn1_nums.count(AMHOT.turn1_nums.count(card)) >= 2 for card in AMHOT.turn1_nums if card != AMHOT.turn1_nums[0]):
                if AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2 or (AMHOT.did_board_pair_on_turn2 and all(num >= 10 for num in AMHOT.turn2_nums[:3])):
                    if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
                        if not AMHOF.is_board_paired_on_flop1 and AMHOT.did_board_pair_on_turn1:  # paired on turn
                            if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                                if not guy_to_right_bet_size:
                                    return 'BET', False
            if any(AMHOT.turn2_nums.count(AMHOT.turn2_nums.count(card)) >= 2 for card in AMHOT.turn2_nums if card != AMHOT.turn2_nums[0]):
                if AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2 or (AMHOT.did_board_pair_on_turn1 and all(num >= 10 for num in AMHOT.turn1_nums[:3])):
                    if not AMHOF.is_board_paired_on_flop2 and AMHOT.did_board_pair_on_turn2:
                        if no_players_to_act_ahead_of_me == 0 and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                            if not guy_to_right_bet_size:
                                return 'BET', False

        # dr3_scenario1 I have 9 10 J Q K straight with ace redraw and nut flush redraw (nothing completed on flop on this board)
        # other board card paired on flop; doesn't matter what hits on turn, if everyone checked on flop
        # and it checks to me in any position on turn -> BET
        # if SPR of myself or opp >= 5.5 then run this
        # TODO: consider on the paired board only doing when lcp or when the third of the paired card comes like it did in this case?
        if (AMHOF.is_board_paired_on_flop1 and AMHOT.turned_nut_straight_turn2 and AMHOF.nothing_completed_flop2 and (AMHOT.turn2_rainbow or AMHOT.turned_nut_flush_draw_turn2)) or \
                (AMHOF.is_board_paired_on_flop2 and AMHOT.turned_nut_straight_turn1 and AMHOF.nothing_completed_flop1 and (AMHOT.turn1_rainbow or AMHOT.turned_nut_flush_draw_turn1)):
            if my_SPR_before_any_betting >= 5.5 or higest_SPR_of_other_players_in_pot >= 5.5:
                if extra_information.get('checked_on_flop') and not guy_to_right_bet_size:
                    return 'BET', False
        # dr3_scenario7 extremely similar to above, board paired one turn, and one of the paired cards is on other turn (crucial)
        # Other turn I have nut straight closed, with top set or nut flush draw - make this second point mandatory since I am running this SEMI-bluff multiway
        # OR it is a rainbow board.
        # And crucially SPR >= 3 for everyone on the table.
        if (AMHOT.did_board_pair_on_turn1 and AMHOF.is_board_paired_on_flop1_with_paired_card_on_of and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and (AMHOT.turn2_rainbow or AMHOT.turned_top_set_turn2 or AMHOT.turned_nut_flush_draw_turn2)) or \
                (AMHOT.did_board_pair_on_turn2 and AMHOF.is_board_paired_on_flop2_with_paired_card_on_of and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and (AMHOT.turn1_rainbow or AMHOT.turned_top_set_turn1 or AMHOT.turned_nut_flush_draw_turn1)):
            if my_SPR_before_any_betting >= 3 and all(spr >= 3 for spr in SPR_of_table_not_including_me.values() if spr):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run6_recent, SPR around 1.3/1.4 I had nut straight on flop board paried on the turn, other board nut wrap rainbow, still nut wrap rainbow on turn
        # Checked to me heads up, I should 100% BET.
        # N.B. important on the turn I have nut straight no flush completed even though board paired.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOT.did_board_pair_on_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and len(set(AMHOT.turn1_suit)) >= 2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOT.did_board_pair_on_turn2 and AMHOT.turned_nut_wrap_draw_turn1 and len(set(AMHOT.turn2_suit)) >= 2):
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0 and extra_information.get('i_bet_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run21_1_recent scenario3, short stack (SPR <1.5) betting and I have nut house with overhouse available, but it is 'complete',
        # i.e. turned_locked_house_bcp_above_queen_turn1
        # I should CALL to short stack, but if anyone 3-bets, then FOLD.
        if AMHOT.turned_locked_house_bcp_above_queen_turn1 or AMHOT.turned_locked_house_bcp_above_queen_turn2:
            if guy_to_right_bet_size:
                if highest_spr_of_bettors_and_callers <= 1.5 and not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run21_1_recent scenario4
        # I was aggressor on flop, OOP, checked to me, trips one board, and nut flush draw nut wrap on other turn.
        # SPR btw myself and opp is <= 2.5 -> BET
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_trips_turn1 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_nut_wrap_draw_turn2) or \
                    (AMHOT.turned_trips_turn2 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn1):
                if my_SPR_before_any_betting <= 2.5 or higest_SPR_of_other_players_in_pot <= 2.5:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # With these SPR's I am going no where.
                        return 'CALL', False
                else:
                    # SPR is high here so be careful?
                    # TODO: would I call a three-bet, I think I might, especially if a straight was completed on board where I have nut wrap nut flush draw
                    # TODO: LIKE IN THIS SCENARIO; A 3 5 Q and I have K J 10 9
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run23_recent scenario5 I have nut straight on flop and turn, and nut flush draw too on turn.
        # Other board tcp paired on flop and on turn, and nothing changed on the turn,
        # i.e. on the paired board, the fourth card was less than or equal to the non-paired card on the flop
        # I should BET from any position and FOLD to a raise.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOT.turned_nut_straight_turn1 and AMHOT.turned_nut_flush_draw_turn1 and
            AMHOF.is_board_paired_on_flop2 and AMHOT.tcp_turn2 and AMHOT.turn2_nums[3] <= AMHOF.flop2_nums[2]) or \
              (AMHOF.flopped_nut_straight_flop2 and AMHOT.turned_nut_straight_turn2 and AMHOT.turned_nut_flush_draw_turn2 and
            AMHOF.is_board_paired_on_flop1 and AMHOT.tcp_turn1 and AMHOT.turn1_nums[3] <= AMHOF.flop1_nums[2]):
            if not guy_to_right_bet_size:
                return 'BET', False
            # TODO: consider adding if someone BET, if I am in position to them I think worth a call.

        # Trips tcp against opp with shallow stack
        # bot_run23_scenario7; I have trips tcp with 4 or more overs, opp who bet's stack is <= 1 SPR; my_spr_before_betting is like 10, i.e.he's a short stack.
        # Other turn nothing completed, I have weak straight draw to non-nuts.
        if guy_to_right_bet_size:
            if highest_spr_of_bettors_and_callers <= 1 and my_SPR_before_any_betting >= 4:
                if AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn1 or AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn2:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False
                elif (AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1 and AMHOT.nothing_completed_turn2) or \
                        (AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn2 and AMHOT.nothing_completed_turn1):
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False
            # Exact same scenario as above, but SPR of opp is higher
            # TODO: add this scenario, not sure as of now, don't mind folding actually, as good chance opp has house

        # Extremely similar to the above, but my SPR is <= 1.5 in this case
        # I suppose above checking my SPR >= 4 is to make sure pot isn't huge?
        # N.B. if I bet on the flop likely I have something on other board too, and SPR is too shallow to do anything else
        if extra_information.get('i_bet_on_flop') and my_SPR_before_any_betting <= 1.5:
            if AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn1 or AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn2:
                return 'BET', False

        # new_bot_run9_2_scenario2 and checked on the flop full ring, I am in middle position
        # I have middle set on flop and turn nothing completed.
        # other turn I turned trips tcp with 4 overcards,
        # checked to me -> BET
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn1 and AMHOT.turned_some_set_turn2) or \
                    (AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn2 and AMHOT.turned_some_set_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # I have too much equity to fold I believe
                    return 'CALL', False

        # Similar to the above, in that person betting is short-stacked
        # new_bot_run9_1_scenario4 I have trips tcp with 4 overcards one flop and still on turn
        # Other flop I have top two pair, and have nut house with overhouse avail on the turn
        # 3 of us in the pot, I am never folding anymore.
        # N.B. One guy is all in on the turn with 2/3 of the pot in his stack, I am in the middle of both
        # and guy to act behind me has bigger stack; I am < 2.5 SPR on turn -> GET IT IN.
        # I am never folding unless we are very deep which won't happen
        if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn2) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_trips_tcp_with_three_or_more_overcards_turn1):
            if my_SPR_before_any_betting <= 2.5 or higest_SPR_of_other_players_in_pot <= 2.5:
                # Too shallow to do anything else my hand is strong, and winning on one board in a lot of cases
                return 'BET', False

        # SEMI-BLUFF;
        # new_bot_run_2_scenario1 checked on flop, we are 3-handed I am OOP.
        # On turn I hit nut house with overhouse avail, and other turn straight completed.
        # I should BET, and fold to any raise with a decent stack or get it in with someone <= 2.5 SPR.
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3:
            if AMHOT.turned_nut_house_with_overhouse_avail_turn1 or AMHOT.turned_nut_house_with_overhouse_avail_turn2:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if highest_spr_of_bettors_and_callers <= 2.5 and not has_it_been_three_bet:
                        # TODO: rethink; this I wanted to add to cover scenario where I bet and someone with SPR <= 2.5 raises all in.
                        # but this will also be hit if someone bets before me with <= 2.5 SPR and I will raise it in, which isn't terrible given flop action.
                        return 'BET', False

        # SEMI-BLUFF;
        # new_bot_run8_scenario4 checked on flop and turn and non-top card paired and I have trips
        # The non-paired card, two of them on other turn
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if in_position:
                if not guy_to_right_bet_size:
                    if (AMHOT.turned_trips_turn1 and not AMHOT.tcp_turn1 and AMHOT.turn2_nums.count(AMHOT.turn1_nums[0]) == 2) or \
                            (AMHOT.turned_trips_turn2 and not AMHOT.tcp_turn2 and AMHOT.turn1_nums.count(AMHOT.turn2_nums[0]) == 2):
                        return 'BET', False

        # new_bot_run4_scenario4 heads up I am OOP
        # straight completed on flop, other flop nothing completed
        # I hit trips (non-tcp) on turn, nothing changes on straight completed board -> BET and fold to any raise
        if extra_information.get('checked_on_flop') and no_players_in_pot == 2:
            if (AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_trips_turn2 and AMHOT.did_straight_complete_on_turn1) or \
                    (AMHOF.is_straight_completed_on_flop2 and AMHOT.turned_trips_turn1 and AMHOT.did_straight_complete_on_turn2):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run9_1_scenario3 I bet on flop with nut straight closed and nothing on other flop.
        # On turn we are heads up and I am IP.
        # On turn flush completed on board where I had straight and I don't have flush,
        # other turn board paired and i have nothing either; I have 2.1 SPR and opp 2.8SPR.
        # He checks to me -> BET (PURE EXPLOIT!!!!! HEADS UP)
        if extra_information.get('i_bet_on_flop') and no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
            if (AMHOT.did_flush_completed_on_turn1 and not AMHOF.is_flush_completed_on_flop1 and AMHOF.is_straight_completed_on_flop1 and AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2) or \
                (AMHOT.did_flush_completed_on_turn2 and not AMHOF.is_flush_completed_on_flop2 and AMHOF.is_straight_completed_on_flop2 and AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1):
                if 2 >= my_SPR_before_any_betting and lowest_SPR_of_other_players_in_pot >= 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run9_scenario5 scenario4 heads up I am OOP checked through on flop
        # board paired since flop high card hit on turn, other board flush completd that wasn't there on the flop
        # I have nothing, should BET as PURE EXPLOIT
        # Doesn't matter SPR? if it was checked on the flop and we are on turn
        if (AMHOF.is_board_paired_on_flop1 and AMHOT.did_flush_completed_on_turn2 and not AMHOF.is_flush_completed_on_flop2) or \
                (AMHOF.is_board_paired_on_flop2 and AMHOT.did_flush_completed_on_turn1 and not AMHOF.is_flush_completed_on_flop1):
            if no_players_in_pot == 2 and not guy_to_right_bet_size and extra_information.get('checked_on_flop'):
                return 'BET', False

        # new_bot_run5_scenario5 # I am hu OOP
        # flop paired bcp, and checked on flop. I have top two cards on turn on this paired board.
        # other board nothing completed on turn and rainbow.
        # or something completed on flop and same on turn
        if AMHOF.high_or_low_paired_board_flop1 == 'low' and AMHOT.turn1_nums[0] in self.num_list and \
                AMHOT.turn1_nums[1] in self.num_list and \
                (AMHOT.nothing_completed_turn2 or (
                        AMHOF.is_flush_completed_on_flop2 or AMHOF.is_board_paired_on_flop2)) or \
                AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOT.turn2_nums[0] in self.num_list and \
                AMHOT.turn2_nums[1] in self.num_list and \
                (AMHOT.nothing_completed_turn1 or (
                        AMHOF.is_flush_completed_on_flop1 or AMHOF.is_board_paired_on_flop1)):
            if no_players_in_pot == 2 and extra_information.get('checked_on_flop'):
                return 'BET', False

        # new_bot_run9_2_scenario4
        # I have trips tcp 4 or more overs from flop and nothing changed on turn
        # (i.e. the non-paired card on turn was smaller than or equal to flop one)
        # other turn non-top card paired.
        # checked on flop and checked to me on turn, any position any num. of players
        # Betting more as a SEMI-bluff
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn1 and AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and
                ((turn_num < AMHOT.flop1_nums[2] for turn_num in AMHOT.turn1_nums if turn_num not in AMHOT.flop1_nums) or AMHOT.turn1_nums[2] == AMHOT.turn1_nums[3]) and
                not AMHOT.board_pair_top_card_turn2) or \
                (AMHOT.turned_trips_tcp_with_four_or_more_overcards_turn2 and AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and
                ((turn_num < AMHOT.flop2_nums[2] for turn_num in AMHOT.turn2_nums if turn_num not in AMHOT.flop2_nums) or AMHOT.turn2_nums[2] == AMHOT.turn2_nums[3]) and
                not AMHOT.board_pair_top_card_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run9_1_scenario5 non-top card paired one turn and one of the cards of the paired is
        # on the other turn; i.e. so only one left out there.
        # Other turn nothing completed, and I have any flush above ten or any straight draw. (N.B. if flush draw check no straight completed)
        # I am last to act full-ring and checked to me on flop and turn
        # new_bot_run21_scenario3 flowed through the below code because it says in_position rather than last to act.
        # to be fair it worked! So let's keep it :)
        # TODO: consider making this <= 4 players in pot? Can leave for now
        # Not necessarily <= 4, but do check if flush draw, straight is not completed and that I AM last to act.
        if extra_information.get('checked_on_flop') and not guy_to_right_bet_size:
            if in_position:
                if (AMHOT.did_board_pair_on_turn1 and not AMHOT.board_pair_top_card_turn1 and AMHOT.board_paired_turn1_card_on_turn2 and
                        ((AMHOT.turned_flush_draw_above_ten_turn2 and not AMHOT.did_straight_complete_on_turn2) or AMHOT.turned_any_straight_draw_turn2)) or \
                    (AMHOT.did_board_pair_on_turn2 and not AMHOT.board_pair_top_card_turn2 and AMHOT.board_paired_turn2_card_on_turn1 and
                        ((AMHOT.turned_flush_draw_above_ten_turn1 and not AMHOT.did_straight_complete_on_turn1) or AMHOT.turned_any_straight_draw_turn1)):
                    if not guy_to_right_bet_size and in_position:
                        return 'BET', False

        # Same as above, but tcp so three of them are accounted for across the boards
        # And on the non-paired board I have a set + any straight or flush draw
        # Short-handed in any position I should BET, it was checked through on the flop
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3:
            if AMHOT.turn1_nums.count(AMHOT.turn1_nums[0]) + AMHOT.turn2_nums.count(AMHOT.turn2_nums[0]) == 3 and AMHOT.turn1_nums[0] == AMHOT.turn2_nums[0]:
                if (not AMHOT.did_board_pair_on_turn1 and AMHOT.turned_some_set_turn1 and (AMHOT.turned_inside_straight_draw_turn1 or AMHOT.turned_any_straight_draw_turn1 or AMHOT.is_wrap_draw_on_turn1 or AMHOT.turned_some_flush_draw_on_turn1)) or \
                    (not AMHOT.did_board_pair_on_turn2 and AMHOT.turned_some_set_turn2 and (AMHOT.turned_inside_straight_draw_turn2 or AMHOT.turned_any_straight_draw_turn2 or AMHOT.is_wrap_draw_on_turn2 or AMHOT.turned_some_flush_draw_on_turn2)):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # SEMI-BLUFF / equity
        # new_bot_run12_scenario5 one turn I have trips bcp, and an ace or king non-paired card
        # Other board I have something rated or two pair with top pair
        if (AMHOT.did_board_pair_on_turn1 and not AMHOT.board_pair_top_card_turn1 and AMHOT.turn1_nums[0] in (14, 13) and AMHOT.turned_trips_turn1 and
                (AMHOT.turned_two_pair_with_top_pair_turn2 or any(hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary))) or \
              (AMHOT.did_board_pair_on_turn2 and not AMHOT.board_pair_top_card_turn2 and AMHOT.turn2_nums[0] in (14, 13) and AMHOT.turned_trips_turn2 and
               (AMHOT.turned_two_pair_with_top_pair_turn1 or any(hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary))):
            if in_position and not guy_to_right_bet_size and extra_information.get('checked_on_flop'):
                return 'BET', False

        # new_bot_run13_scenario1 quite a specific scenario, but important
        # It is a follow on from the flop; where I have nut house one flop and other one I have two pair with top pair and top pair is ace,
        # nothing completed and rainbow flop.
        # On the turn whatever happens lowest SPR between myself and opp is <= 2 ->BET and get it in.
        if my_SPR_before_any_betting <= 2 or higest_SPR_of_other_players_in_pot <= 2:
            if (AMHOF.flopped_nut_house_on_flop1 and AMHOF.flopped_two_pair_with_top_pair_flop2 and AMHOF.is_flop2_rainbow and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_house_on_flop2 and AMHOF.flopped_two_pair_with_top_pair_flop1 and AMHOF.is_flop1_rainbow and AMHOF.nothing_completed_flop1):
                return 'BET', False

        # SEMI-BLUFF
        # new_bot_run_22_scenario3
        # short-handed or heads up, I am last to act;
        # opp bet on flop and checked on turn
        # one flop bcp and on turn A or K hit that wasn't there on the flop
        # Other turn either flush completed or board paired
        # Our SPR is between 3.5 - 6 ; checked to me after bet into me on turn -> BET
        # TODO: come back later if this bites me I don't hate the play but I'm not in love with it
        if extra_information.get('opp_bet_on_flop'):
            if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size and no_players_in_pot <= 3:
                if (AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flop1_nums[0] not in (14,13) and AMHOT.turn1_nums[0] in (14,13) and
                    ((not AMHOF.is_board_paired_on_flop2 and AMHOT.did_board_pair_on_turn2) or (not AMHOF.is_flush_completed_on_flop2 and AMHOT.did_flush_completed_on_turn2))) or \
                    (AMHOF.high_or_low_paired_board_flop2=='low' and AMHOF.flop2_nums[0] not in (14,13) and AMHOT.turn2_nums[0] in (14,13) and
                    ((not AMHOF.is_board_paired_on_flop1 and AMHOT.did_board_pair_on_turn1) or (not AMHOF.is_flush_completed_on_flop1 and AMHOT.did_flush_complete_on_turn2))):
                    if 3.5 <= my_SPR_before_any_betting <= 6 or all(3.5 <= spr <= 6 for spr in SPR_of_table_not_including_me.values() if spr):
                        return 'BET', False

                # TODO: consider removing the next 3 batches of scenarios? - leave them for now; I want to make my decisions easy, this leaves
                # a potentially very awkward decision on the river.
                # Next three batches of SCENARIOs below are similar, my hand is not super strong but given how things developed they are okay to proceed.
                # bot_run12_scenario3_nut_house_over_house_avail_checked_on_flop_noth_complete_ob
                # TODO: for below consider adding if the house is 'locked'; i.e. if the board pairing turn has many overcards to non-paired card.
                if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and turned_something_weak_turn2) or \
                        (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and turned_something_weak_turn1):
                    if extra_information.get('checked_on_flop'):
                        if in_position:
                            if not guy_to_right_bet_size:
                                return 'BET', False
                            else:
                                if not has_it_been_three_bet:  # careful someone could have overhouse
                                    return 'CALL', False
                                else:
                                    if my_SPR_before_any_betting <= 2.5 or higest_SPR_of_other_players_in_pot <= 2.5:
                                        return 'BET', False
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            # dr_scenario2, if our SPR's were very high, I reckon I would fold to a 3-bet?
                            # OK, let's FOLD if there are more than two of us in the pot that have shown interest.
                            # OR if my other hand is strong made?
                            if has_it_been_three_bet and my_SPR_before_any_betting >= 10 and highest_spr_of_bettors_and_callers >= 10:
                                # Better spots if someone is willing to get it in this deep.
                                return 'FOLD', False
                            return 'CALL', False
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        # so long as it hasn't been 3-bet my hand too strong to fold; due to checks on flop.
                        return 'CALL', False

        # new_bot_run21_scenario4;
        # trips tcp on the flop, and I hit nut house with overhouse on turn (this is 99% of the time the nuts)
        # Other turn I hit nut straight
        # I should 100% be getting this in no matter what.
        if (AMHOF.high_or_low_paired_board_flop1=='high' and AMHOT.turned_nut_house_with_overhouse_avail_turn1 and AMHOT.turned_nut_straight_turn2) or \
            (AMHOF.high_or_low_paired_board_flop2=='high' and AMHOT.turned_nut_house_with_overhouse_avail_turn2 and AMHOT.turned_nut_straight_turn1):
            return 'BET', True

        # new_bot_run21_scenario1_2;
        # trips tcp on flop, and it was checked around, on turn nothing changed on board paired (a lower non-paired card hit)
        # on other flop flush completed and I have trips; I had top set here.
        # I bet on flop.
        # My SPR is just under 3.
        if (AMHOT.turned_trips_tcp_with_overcards_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_flush_completed_on_turn2) or \
                (AMHOT.turned_trips_tcp_with_overcards_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_flush_completed_on_turn1):
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if my_SPR_before_any_betting >= 2.5 and guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                    return 'CALL', False

        # BOTH BOARDS PAIRED ON TURN SCENARIOS ########

        # new_bot_run20 scenario8
        # Opp was aggressor on the flop, where one flop straight completed and other nothing completed
        # on turn both boards pair and I have nut house with overhouse avail on board not completed on flop
        # other turn I have nut straight still but board paired (crucially there was a flush draw on the flop that did not complete)
        # SPR <= 2.5 -> GET IT IN
        if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and AMHOF.nothing_completed_flop1 and AMHOT.turned_nut_straight_on_board_paired_turn2 and not AMHOF.is_board_paired_on_flop2 and not AMHOT.flush_completed_paired_turn2) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and AMHOF.nothing_completed_flop2 and AMHOT.turned_nut_straight_on_board_paired_turn1 and not AMHOF.is_board_paired_on_flop1 and not AMHOT.flush_completed_paired_turn1):
            # TODO: worth considering if opp was aggressor? As someone with overhouse (not so likely but possible) has me in bad shape.
            #   OR consider adding that it is heads up?
            if my_SPR_before_any_betting <= 2.5 and no_players_in_pot == 2:
                return 'BET', False

        # new_bot_run20_scenario3 second nut house with overhouse avail, and trips on other turn non-tcp
        # on flop neither board was paired, we are short-handed, was checked on flop
        # if full-ring oop, check call or BET on the river if checked through on turn
        # if full-ring ip, bet if checked to me
        # if short-handed bet from any position if no one has bet yet
        if extra_information.get('checked_on_flop'):
            if ((AMHOT.turned_second_nut_house_turn1 or AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn1) and (AMHOT.turned_trips_turn2 or AMHOT.turned_weak_house_turn2)) or \
                ((AMHOT.turned_second_nut_house_turn2 or AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2) and (AMHOT.turned_trips_turn1 or AMHOT.turned_weak_house_turn1)):
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                    else:
                        if guy_to_right_bet_size and not has_it_been_three_bet:
                            return 'CALL', False

        # snips2_turn_scenario1; similar to above but blanket
        # second nut house bcp; checked on flop or I bet on flop and checked to me on turn and I am IP
        # SEMI-BLUFF bet
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn1 and (AMHOT.nothing_completed_turn2 or AMHOT.two_same_nut_straight_blockers_accounted_for_turn2)) or \
                    (AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2 and (AMHOT.nothing_completed_turn1 or AMHOT.two_same_nut_straight_blockers_accounted_for_turn1)):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
        
        # new_bot_run16_scneario2;
        # I was aggressor on flop, on turn SPR <= 0.5 between myself and opp, I hit flush draw one turn.
        # Other turn board paired where I had nut straight on flop -> BET.
        if extra_information.get('i_bet_on_flop') and (higest_SPR_of_other_players_in_pot <= 0.5 or my_SPR_before_any_betting <= 0.5):
            if (AMHOT.turned_flush_above_ten_turn1 and AMHOT.turned_nut_straight_on_board_paired_turn2) or \
                    (AMHOT.turned_flush_above_ten_turn2 and AMHOT.turned_nut_straight_on_board_paired_turn1):
                return 'BET', False
            if (AMHOT.turned_some_set_turn1 and AMHOT.turned_nut_straight_on_board_paired_turn2) or \
                    (AMHOT.turned_some_set_turn2 and AMHOT.turned_nut_straight_on_board_paired_turn1):
                return 'BET', False

        # BLUFF CATCHER with decent equity and good play
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_trips_tcp_turn1 and not AMHOF.is_board_paired_on_flop1 and AMHOT.flush_completed_seven_flush_cards_accounted_for_turn2 and AMHOT.turned_flush_above_ten_turn2) or \
                (AMHOT.turned_trips_tcp_turn2 and not AMHOF.is_board_paired_on_flop2 and AMHOT.flush_completed_seven_flush_cards_accounted_for_turn1 and AMHOT.turned_flush_above_ten_turn1):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # SEMI-BLUFF old_bot_run6_2_scenario1;
        # checked on flop and on turn to me, in position, full-ring.
        # bottom card paired on one turn where straight was completed on flop
        # And on other turn I turned nut AKQJ10 straight and I have K Q Q in my hand; crucially code that I have two of the nums blocked off, Q Q in this case
        if (AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 and AMHOT.two_same_nut_straight_blockers_accounted_for_turn1 and not AMHOF.is_board_paired_on_flop2 and not AMHOT.board_pair_top_card_turn2 and AMHOT.did_board_pair_on_turn2) or \
              (AMHOT.AKQJ10_nut_straight_in_my_hand_turn2 and AMHOT.two_same_nut_straight_blockers_accounted_for_turn2 and not AMHOF.is_board_paired_on_flop1 and not AMHOT.board_pair_top_card_turn1 and AMHOT.did_board_pair_on_turn1):
            if extra_information.get('checked_on_flop') and in_position and not guy_to_right_bet_size:
                return 'BET', False

        # SEMI-BLUFF CALLING
        # old_bot_run6_1 scenario6; checked on flop, opp bet on turn but not 3-bet
        # I have nut straight closed and underhouse (any house) on other turn.
        # I am IP to bettor, importantly-ish
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1 == 'C' and AMHOT.turned_any_house_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2 == 'C' and AMHOT.turned_any_house_turn1):
            # TODO: potentially reconsider if I bet on flop and then opp leads out on turn, he must have something? But could be nut straight, so I am 3/4 him :)
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet and am_i_in_position_to_bettor:
                        return 'CALL', False
                else:
                    if no_players_to_act_ahead_of_me == 0:
                        return 'BET', False

        # SEMI-BLUFF borderline pure bluff
        # heads up or shoft-handed any position if checked to me
        # On flop bottom card paired and non paired card > 10, and on turn higher non-paired card hit
        # On turn I have top two pair A or K one-toned flush draw flop (or say set)
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3:
            if (AMHOF.high_or_low_paired_board_flop1 == 'low' and AMHOT.turn1_nums[0] >= 10 and AMHOT.turn1_nums[0] > AMHOF.flop1_nums[0] and
                (AMHOT.turned_top_two_pair_turn2 or AMHOT.turned_some_set_turn2) and AMHOT.one_toned_turn2) or \
                (AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOT.turn2_nums[0] >= 10 and AMHOT.turn2_nums[0] > AMHOF.flop2_nums[0] and
                 (AMHOT.turned_top_two_pair_turn1 or AMHOT.turned_some_set_turn1) and AMHOT.one_toned_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # PURE BLUFF
        # old_bot_run5_scenario1;
        # checked on flop, on turn top card paired and that top card is on other turn
        # Other turn nothing completed,we are heads up and I am IP, checked to me
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3 and in_position:
            if AMHOF.nothing_completed_flop1 and AMHOF.nothing_completed_flop2:
                if (AMHOT.did_board_pair_on_turn1 and AMHOT.board_paired_turn1_card_on_turn2 and AMHOT.nothing_completed_turn2) or \
                        (AMHOT.did_board_pair_on_turn2 and AMHOT.board_paired_turn2_card_on_turn1 and AMHOT.nothing_completed_turn1):
                    if not guy_to_right_bet_size:
                        return 'BET', False
        # PURE BLUFF
        # old_bot_run6_1_scenario4, checked on flop, short-handed
        # AKQJ10 straight completed on the turn
        # And other board low paired, with non-paired card being one of the nums that completes the nut AKQJ10 straight
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3 and in_position:
            if (AMHOT.two_cards_completing_AKQJ10_straight_turn1 and any(num in AMHOT.turn2_nums for num in AMHOT.two_cards_completing_AKQJ10_straight_turn1[0]) and
                not AMHOT.board_pair_top_card_turn2) or \
                (AMHOT.two_cards_completing_AKQJ10_straight_turn2 and any(num in AMHOT.turn1_nums for num in AMHOT.two_cards_completing_AKQJ10_straight_turn2[0]) and
                    not AMHOT.board_pair_top_card_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Check folding, my hand is not strong enough
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def flush_completed_on_turn_play(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                     hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                     hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                     my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, SPR_of_table_not_including_me,
                                     higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor, lowest_SPR_of_other_players_in_pot,
                                     lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers, in_position):

        # snips2_scenario10; heads up I am OOP, I was aggressor on flop, my SPR is 3.2 his is a bit larger
        # on flop I had top set with nut flush blocker, and two pair with top pair on other flop;
        # on turn flush completed, and straight completed on other board, but there is a flush draw on it. Non-obv straight imo completed.
        # TODO: could add that there is one or more nut blockers accounted for? 9 in this case is accounted
        #  for on other turn OR that I have the nut flush blocker on other board or some flush draw even
        #   ANOTHER thought: extend this to 3-ways?
        if no_players_in_pot == 2 and not guy_to_right_bet_size and extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_nut_flush_blocker_flop1 and AMHOT.did_straight_complete_on_turn2 and AMHOT.is_flush_draw_on_turn2) or \
                (AMHOT.turned_nut_flush_blocker_flop2 and AMHOT.did_straight_complete_on_turn1 and AMHOT.is_flush_draw_on_turn1):
                return 'BET', False

        # bot_run47_scenario4 hit second nut flush on both boards, checked on flop, call a bet on turn and river
        # as long as it has NOT been 3-bet
        if AMHOT.turned_second_nut_flush_turn1 and AMHOT.turned_second_nut_flush_turn2:
            if extra_information.get('checked_on_flop'):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
        
        # I have second nut flush & something decent on other board
        # TODO: check that I FOLD on river if opp continues aggression?
        if in_position:
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if AMHOT.turned_second_nut_flush_turn1 and any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                                                hand_ratings_turn2_summary.get('stronger_draw'),
                                                                hand_ratings_turn2_summary.get('shared_nuts'),
                                                                hand_ratings_turn2_summary.get('current_nuts')]):
                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                                if hand_ratings_turn2_summary.get('stronger_draw') or hand_ratings_turn2_summary.get('current_nuts') or \
                                    hand_ratings_turn2_summary.get('shared_nuts'):
                                    return 'CALL', False
                    else:
                        return 'BET', False
                if AMHOT.turned_second_nut_flush_turn2 and any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                                                hand_ratings_turn1_summary.get('stronger_draw'),
                                                                hand_ratings_turn1_summary.get('shared_nuts'),
                                                                hand_ratings_turn1_summary.get('current_nuts')]):
                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                                if hand_ratings_turn1_summary.get('stronger_draw') or hand_ratings_turn1_summary.get('current_nuts') or \
                                        hand_ratings_turn1_summary.get('shared_nuts'):
                                    return 'CALL', False
                    else:
                        return 'BET', False

        # bot_run47_scenario8 I bet on flop and hit some flush above 10 one turn and other hit nut straight on closed board
        # BET from any position, although I am losing to nut flush, I am beating any non-flushes,
        # and 3/4ing someone with same straight on other board without the nut flush
        # THE THOUGHT behind getting it in is that opp with nut straight may likely get it in. My hand is generally quite strong.
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if (AMHOT.turned_flush_above_ten_turn1 and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C') or \
                    (AMHOT.turned_flush_above_ten_turn2 and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1 == 'C'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    # I still think FOLD to three-bet here, I could have nut flush, think of it that way, and then I'd be going all in
                    # else:
                    #     # not quite sure, call for now but see what happens in future
                    #     return 'CALL', False

        # SEMI-BLUFFING
        # bot_run60_scenario1 I am in position flush completed on turn, checked to me and I have greater than 10 high flush on one turn,
        # Other turn in game straight completed; but I think I would just BET as semi-bluff here, and fold to any resistance.
        # being in position if any callers I can check down on river and realise my equity
        # OTHER turn either rainbow or two flush draws; these boards are best to semi-bluff on
        # Otherwise take your hand to showdown and realise your equity, not a bad option
        if extra_information.get('checked_on_flop'):
            if in_position:
                # important only bet if pot is not too big and bet is enough for opp to fold
                if higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                    if not AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_flush_above_ten_turn1 and \
                        (AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2 or
                         (AMHOT.did_board_pair_on_turn2 and all(num >= 10 for num in AMHOT.turn2_nums[:3]))):
                        if not guy_to_right_bet_size:
                            return 'BET', False

                    if not AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_flush_above_ten_turn2 and \
                        (AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2 or
                         (AMHOT.did_board_pair_on_turn1 and all(num >= 10 for num in AMHOT.turn1_nums[:3]))):
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # SEMI-bluffing
        # bot_run47 scenario10 I was aggressor on flop, flush completed (which I don't have)
        # other turn I have either two flush draws or one nut flush draw
        # and I am IP last to act (this is crucial) SHORT HANDED
        if extra_information.get('i_bet_on_flop') and (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if AMHOT.did_flush_completed_on_turn1 and (AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2):
                    if not guy_to_right_bet_size:
                        return 'BET', False

                if AMHOT.did_flush_completed_on_turn2 and (AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # EXPLOIT bluff with bare ace on flush completed turn
        # bot_run42_scenario6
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
                    if not guy_to_right_bet_size and lowest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                        if no_players_to_act_ahead_of_me <= 1:
                            return 'BET', False
            if AMHOT.did_flush_completed_on_turn2 and [AMHOT.nut_flush_nums_turn2,
                                                       AMHOT.nut_flush_suit_turn2] in my_hand:
                if AMHOF.nothing_completed_flop1 or (
                        AMHOF.nothing_completed_flop1 and AMHOT.did_straight_complete_on_turn1) or (
                        AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_some_set_turn1):
                    if not guy_to_right_bet_size and lowest_SPR_of_other_players_in_pot >= 2.5 and my_SPR_before_any_betting >= 2.5:
                        if no_players_to_act_ahead_of_me <= 1:
                            return 'BET', False

        # SEMI-BLUFF
        # From flop, if flush completed, and nothing changed on turn, and other board is either dry or draw heavy.
        # Heads up in position -> BET
        # TODO: extend it to 3-way? and extend to opp betting then checking?
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                if (AMHOF.is_flush_completed_on_flop1 or AMHOT.did_flush_completed_on_turn1) and \
                    (AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2):
                    if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        return 'BET', False
                if (AMHOF.is_flush_completed_on_flop2 or AMHOT.did_flush_completed_on_turn2) and \
                    (AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2):
                    if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        return 'BET', False

        # SEMI-bluff general
        # Opp bet on flop but checked when flush completed; HEADS UP ONLY do this
        if extra_information.get('opp_bet_on_flop') and no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
            if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                if not AMHOF.is_flush_completed_on_flop1 or AMHOT.did_flush_completed_on_turn1:
                    if AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                if not AMHOF.is_flush_completed_on_flop2 or AMHOT.did_flush_completed_on_turn2:
                    if AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # bot_run97_scenario3 turned closed nut straight wasn't there on flop
        # other turn flush completed, opp bet on flop then checked to me on turn heads up, I have set on flush completed turn
        # To make it simpler, I have nuts with redraw IP -> BET
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_flush_completed_on_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_flush_completed_on_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet and am_i_in_position_to_bettor:
                        return 'CALL', False
            # else:
            #     if guy_to_right_bet_size and not has_it_been_three_bet:
            #         # If it is 3-bet someone has nut flush and I'm not getting rolled necessary but maybe
            #         # if they have the nut straight too but I have set redraw too.
            #         # TODO: add that if I BET and it was raised and back to me and I'm last to act to call!!!
            #         return 'CALL', False

        # SEMI-BLUFF - if I am IP and hit nut straight checked to me and I am last to act
        if no_players_to_act_ahead_of_me == 0 or (no_players_in_pot <= 3 and extra_information.get('checked_on_flop') and no_players_to_act_ahead_of_me <= 1):
            if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                # If SPR's any lower, I would check and take a free card on the river. And semi-bluff/bet for value then.
                if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
                    return 'BET', False

        # bot_run103 flush completed and I have 10 high flush, other flop/turn I have top set nut flush draw and on turn straight completed
        # If BET I should call at least if SPR >= 3
        if (AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_flush_above_ten_turn1 and AMHOT.turned_top_set_turn2 and AMHOT.turned_nut_flush_draw_turn2) or \
                (AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_flush_above_ten_turn2 and AMHOT.turned_top_set_turn1 and AMHOT.turned_nut_flush_draw_turn1):
            # guy could have nut straight and be betting so worth a call for sure if it in not three bet
            # TODO: maybe add SPR considerations? or even get it in heads up if SPR not super high?
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run_7_recent scenario2 I hit nut straight (closed) on one turn, other turn flush completed
        # it was checked on flop, and I am OOP; I am SEMI-BLUFFING, fold to ANY raise
        # TODO: remove this? or make it tighten in a lot of ways, would I do this FULL RING OOP WITH ANY SPR?
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.did_flush_completed_on_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.did_flush_completed_on_turn1):
            if extra_information.get('checked_on_flop') and not guy_to_right_bet_size:
                return 'BET', False

        # bot_run22_1_scenario1 very similar to the above, which I need to change/add thing to
        # checked on flop, I hit closed nut straight one turn, other one flush completed but I have set.
        # Everyone in post has SPR >= 3; I should CALL a bet, and if still nut straight on river shove/call off
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.did_flush_completed_on_turn2 and AMHOT.turned_some_set_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.did_flush_completed_on_turn1 and AMHOT.turned_some_set_turn1):
            # TODO: think about adding if last or second last to bet is acting? because that means most of people checked/so unlikely to have nut flush?
            # But maybe no need to add this, just food for thought.
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 3 and lowest_spr_of_bettors_and_callers >= 3:
                    return 'CALL', False

        # bot_run7_recent scenario3 I had top set on flop and flush completed on turn,
        # other turn I have nut wrap AKQJ10, and nut flush draw
        # SPR of others is <= 1.5, even if it was larger I should most definitely CALL a bet, unless it's been 3-bet then
        # argument for folding is there.
        if AMHOT.turned_top_set_turn1 and AMHOT.did_flush_completed_on_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2) or \
                AMHOT.turned_top_set_turn2 and AMHOT.did_flush_completed_on_turn2 and AMHOT.turned_nut_wrap_draw_turn1 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # I have a lot of equity, unless it has been three-bet, I should call
                    return 'CALL', False

        # new_bot_run9 I have second nut flush one board, checked to me on flop and turn and I am last to act
        # or let's say in position
        if extra_information.get('checked_on_flop'):
            if in_position:
                if AMHOT.turned_second_nut_flush_turn1 or AMHOT.turned_second_nut_flush_turn2:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # SEMI-BLUFF / equity
        # new_bot_run16 scenario4; I turned second nut flush, but flush already completed on flop, checked on flop
        # other turn either not completed or I have nut straight
        # Not sure the straight is needed; maybe it is because someone could have straight?
        if (AMHOT.turned_second_nut_flush_turn1 and AMHOF.is_flush_completed_on_flop1 and AMHOT.turned_nut_straight_turn2) or \
                (AMHOT.turned_second_nut_flush_turn2 and AMHOF.is_flush_completed_on_flop2 and AMHOT.turned_nut_straight_turn1):
            if extra_information.get('checked_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor and not has_it_been_three_bet:
                        return 'CALL', False

        # SEMI-BLUFF / equity
        # old_bot_run6_1_scenario2
        # On turn both flushes completed, and I have second nut flush one turn and middle set on other (was top set on the flop)
        # TODO: N.B. I was check raising on flop but didn't get a chance as no one bet, but i_bet_on_flop is still marked as True in extra_information
        #   so I add an my_SPR_before_any_betting check
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_second_nut_flush_turn1 and AMHOF.flopped_what_set_flop2=='top') or \
                (AMHOT.turned_second_nut_flush_turn2 and AMHOF.flopped_what_set_flop1=='top'):
                if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 10:
                    return 'CALL', False

        # new_bot_run9_scenario2 I have middle set both flops and small flush on one turn (was there from flop)
        # I was aggressor on flop, it is heads up I am OOP. I checked and he bets, and my SPR is 6.
        # His SPR is higher, I should defo call at least.
        if extra_information.get('i_bet_on_flop'):
            if guy_to_right_bet_size:
                if (AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_any_flush_flop1 and AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2) or \
                     (AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_any_flush_flop2 and AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2):
                    if my_SPR_before_any_betting >= 4 and lowest_spr_of_bettors_and_callers >= 4:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # Almost a pure bluff
        # new_bot_run5_scenario7 flush completed on one turn, other turn nothing completed and I have nut straight draw
        # We are heads up and I am OOP, and it was checked on the flop.
        if extra_information.get('checked_on_flop') and no_players_in_pot == 2:
            if AMHOT.did_flush_completed_on_turn1 and not AMHOF.is_flush_completed_on_flop1 and (AMHOT.turned_any_straight_draw_turn2 or AMHOT.turned_some_wrap_draw_turn2) or \
                    AMHOT.did_flush_completed_on_turn2 and not AMHOF.is_flush_completed_on_flop2 and (AMHOT.turned_any_straight_draw_turn1 or AMHOT.turned_some_wrap_draw_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run5_scenario8
        # Checked on flop we are hu and I am OOP
        # I hit flush above 10, and have a set on other board (with flush draw above 10 but straight completed)
        # Should bet.
        if extra_information.get('checked_on_flop') and no_players_in_pot == 2:
            if (AMHOT.turned_flush_above_ten_turn1 and AMHOT.turned_some_set_turn2 and (AMHOT.turn2_rainbow or (AMHOT.turned_some_flush_draw_on_turn2))) or \
                (AMHOT.turned_flush_above_ten_turn2 and AMHOT.turned_some_set_turn1 and (AMHOT.turn1_rainbow or (AMHOT.turned_some_flush_draw_on_turn1))):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run9_2_scenario5;
        # Both flops straight completed closed, opponent bet on turn I am in position to him,
        # on the turn we are heads up with SPR of around 2;
        # flush completes on turn and opponent checks; regardless of my hand I am betting.
        # Given SPR and how it was played opponent would BET if he had nut straight on the other turn.
        # MY HAND DOESN't MATTER IN THIS SCENARIO
        if extra_information.get('opp_bet_on_flop') and no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
            if my_SPR_before_any_betting >= 2 and higest_SPR_of_other_players_in_pot >= 2:
                if (AMHOF.is_straight_completed_on_flop1 and AMHOF.is_straight_completed_on_flop2 and
                        ((AMHOT.did_flush_completed_on_turn1 and AMHOT.did_straight_complete_on_turn2) or
                         AMHOT.did_flush_completed_on_turn2 and AMHOT.did_straight_complete_on_turn1)):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Pure bluff- playing opp's hand
        # new_bot_run25 scenario4; opp bet on flop and checked on turn, heads up and I am IP
        # Opp's SPR on turn is between 1 and 2
        # flop was one toned flush one board, other one nothing completed on the turn; two high and two low cards one flush draw but won't code this
        if extra_information.get('opp_bet_on_flop') and no_players_in_pot == 2:
            if in_position and 1 <= higest_SPR_of_other_players_in_pot <= 2:
                if (AMHOF.flop1_one_toned and AMHOF.is_flush_draw_on_flop1 and AMHOT.did_flush_completed_on_turn1 and AMHOF.nothing_completed_flop2) or \
                        (AMHOF.flop2_one_toned and AMHOF.is_flush_draw_on_flop2 and AMHOT.did_flush_completed_on_turn2 and AMHOF.nothing_completed_flop1):
                    if not guy_to_right_bet_size:
                        return 'BET', False

    # SEMI-BLUFF SIMILAR TO ABOVE but other board closed straight completed and some blockers between my hand and nums on other turn
    # old_bot_run6_1_scenario17; checked to me ip full ring, checked on flop too
    # baby flush with seven flush cards accounted for; other turn nut closed straight completed on turn with any 2 nut straight blockers between my hand and nums on other turn
    # TODO: maybe - I removed condition for nut straight being closed, I think it's okay but maybe add it back in?
        if (AMHOT.turned_some_flush_turn1 and AMHOT.flush_completed_seven_flush_cards_accounted_for_turn1 and AMHOT.two_mixed_nut_straight_blockers_accounted_for_turn2) or \
                (AMHOT.turned_some_flush_turn2 and AMHOT.flush_completed_seven_flush_cards_accounted_for_turn2 and AMHOT.two_mixed_nut_straight_blockers_accounted_for_turn1):
            if extra_information.get('checked_on_flop') and in_position and not guy_to_right_bet_size:
                return 'BET', False

        # check/folding
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def turned_top_set_nothing_completed_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                   hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                   hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                                   my_SPR_before_any_betting, no_players_in_pot, SPR_of_table_not_including_me,
                                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor, chips_detection, my_position,
                                                   has_it_been_three_bet, in_position):

        # if we are in here, it means I have top_set_nothing_complete on at least one turn
        # if SPR is low, then just get it in regardless of other turn as long as other
        # bot_run13_scenario1 - top_set_two_toned_board_nothing_complete_ob_low_SPR
        # N.B. It was SPR of 1 before, but looking at dr3_scenario2 should be 1.5
        # TODO: consider only getting it in with 1 but if I have more equity like in dr3 above then doing 1.5?
        # i.e. splitting below out.
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', True

        # top set one turn nothing completed and something rated on other
        # Play should depend on how draw heavy turn is where I have top set, AND on how strong my other rated hand is!
        if (AMHOT.turned_top_set_nothing_completed_turn1 and hit_anything_rated_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and hit_anything_rated_turn1):
            # e.g. if I have nut straight here vs. weak draw it is raising and getting it in here
            # in both cases, but should not be doing that.
            # See bot_run29_scenario2 on turn.

            # turn where I have top set on less draw heavy turn
            if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turn1_rainbow) or \
                    (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turn2_rainbow):
                # top set one-toned, should get it in for sure;
                # TODO: in particular if you are drawing to the nuts or have the nuts on other turn N.B. a draw is actually better than something made or less draw heavy on other turn
                return 'BET', True

            # other turn where I don't have top set I have something strong
            if (AMHOT.turned_top_set_nothing_completed_turn1 and any(hand_ratings_turn2_summary[rated] for rated in hand_ratings_turn2_summary if rated !='weaker_draw')) or \
                    (AMHOT.turned_top_set_nothing_completed_turn2 and any(hand_ratings_turn1_summary[rated] for rated in hand_ratings_turn1_summary if rated !='weaker_draw')):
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
                    # Think about getting it in, I actually prefer getting it in if my top set board is more drawy
                    return 'CALL', False

        # dr3_scenario3 top set nothing completed + draws on other non-completed turn
        # N.B. Any two-way draws like (flush + straight draw) or (double flush draw) or (wrap on rainbow turn) -> GET IT IN.
        if AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.turned_some_straight_and_flush_draw_turn2 or (
                AMHOT.turn2_rainbow and AMHOT.turned_some_wrap_draw_turn2) or AMHOT.turned_double_flush_draw_turn2):
            return 'BET', False
        if AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.turned_some_straight_and_flush_draw_turn1 or (
                AMHOT.turn1_rainbow and AMHOT.turned_some_wrap_draw_turn1) or AMHOT.turned_double_flush_draw_turn1):
            return 'BET', False

        # bot_run25 scenario1 top_set_noth_completed one turn, other turn straight completed
        # (but I have some re-draw to higher straight/wrap OR any set OR flush draw is on board with higher straight possible)
        # Crucially SPR is >= 2.5 and someone is betting into us who is in position to us. Would I fold if it was less though?
        # I wouldn't fold so let's ignore SPR for now. - THINK about this one. The idea is that there is enough for opp to
        # fold on river too.
        # Actually I think only call if SPR >= 3. You have to have implied odds for river
        # Because the straight is unlikely to change. In video it is 2-3 so let's say 2 for now.
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_nut_straight_draw_turn2) or (
                AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and  AMHOT.turned_nut_straight_draw_turn1):
            if in_position:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        # TODO: CONSIDER ADDING SPR CONDITION HERE or call 3-bet? or if more than one player/caller in pot?
                        # I think I would call, if I have the NUT WRAP on the straight completed board
                        return 'CALL', False
                # If checked to me check and take free card - I think; could bet tbh ;
                if extra_information.get('checked_on_flop'):
                    # covers case opponent completely missed the board
                    if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                if extra_information.get('opp_bet_on_flop') and no_players_to_act_ahead_of_me == 0:
                    # If we are here it means opp BET on Flop but checked on turn! Sign of weakness for sure
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Similar to above scenario; I have nut flush draw on straight completed turn, and top set noth completed other turn
        # CRUCIALLY SPR is around 3-5 here, which is a VERY AWKWARD SPR on the river if I BET OOP and someone calls.
        # Because most river cards will complete the board in some way.
        # So with this SPR (say between 3-5), better to CHECK RAISE.
        # We don't mind taking a free card, but if OPP BETS I don't mind getting it in.
        # N.B. after recent play, only get it in if you have like two pair or higher straight draw, or any combi of two things on the straight
        # completed board - this is crucial; if not, then take free card if you are OOP especially
        # bot_run60_scenario2
        # Top set nothing completely one turn, and other turn any flush draw and any two pairs on straight completed turn -> BET GET IT IN
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and ((AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_some_flush_draw_on_turn2) and (AMHOT.turned_some_set_turn2 or AMHOT.turned_any_two_pair_in_my_hand_turn2))) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and ((AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_some_flush_draw_on_turn1) and (AMHOT.turned_some_set_turn1 or AMHOT.turned_any_two_pair_in_my_hand_turn1))):
            return 'BET', False
        # Similar to above but on other turn I have only a set or nut/second nut flush draw on straight completed board
        # If full ring I prefer a check? so no need to code it, unless someone bets?
        # Short-handed IP can be more aggro
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and
                (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_some_set_turn2 or AMHOT.turned_second_nut_flush_draw_turn2)) or \
           (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and
                (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_some_set_turn1 or AMHOT.turned_second_nut_flush_draw_turn1)):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        return 'CALL', False
        
        # SEMI-BLUFFING
        # bot_run40_scenario1
        # If opp bet with straight completed on flop, then checks on turn when nothing changed on that turn, and
        # on other turn I have top set noth completed, SPR >= 3, if heads up -> BET
        if AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.turn1_rainbow or AMHOT.turned_some_flush_draw_on_turn1):
            # N.B. second condition below guarantees no higher straight was completed
            if AMHOF.low_closed_straight_on_flop2 and (AMHOT.turn2_nums[0] - AMHOT.turn2_nums[1] >= 3):
                if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0 and extra_information.get('opp_bet_on_flop'):
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False
        if AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.turn2_rainbow or AMHOT.turned_some_flush_draw_on_turn2):
            # N.B. second condition below guarantees no higher straight was completed
            if AMHOF.low_closed_straight_on_flop1 and (AMHOT.turn1_nums[0] - AMHOT.turn1_nums[1] >= 3):
                if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0 and extra_information.get('opp_bet_on_flop'):
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # BLANKET SEMI-BLUFF
        # a few missed opportunities where I have top-set nothing completed one turn and other one either not completed or completed
        # I should bet if it is checked to me, if raised then FOLD for now, but add more later as I face more scenarios
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_top_set_nothing_completed_turn2:
                if in_position:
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
                AMHOT.turned_some_set_turn2 or AMHOT.turned_any_two_pair_in_my_hand_turn2 or AMHOT.turned_any_straight_draw_turn2 or AMHOT.turned_some_wrap_draw_turn2)) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and not AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_some_flush_draw_on_turn1 and (
                AMHOT.turned_some_set_turn1 or AMHOT.turned_any_two_pair_in_my_hand_turn1 or AMHOT.turned_any_straight_draw_turn1 or AMHOT.turned_some_wrap_draw_turn1)):
            # do not change 2.2
            # TODO: make sure follow on river, I go all in no matter what from here
            if my_SPR_before_any_betting <= 2.2 or higest_SPR_of_other_players_in_pot <= 2.2:
                return 'BET', False

        # I have top set noth completed, and there is a bet and at least one caller, and SPR of all is say >= 4
        # Then call if it has not been 3-bet.
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                    return 'CALL', False

        # SEMI-BLUFF
        # new_bot_run3_scenario1 top set nothing completed one turn and nut flush draw, other turn straight completed
        # other turn doesn't really matter actually in this case.
        # heads up and it is checked to me and SPR <= 2.5 between us -> BET
        # and GET IT IN if raised
        if (AMHOT.turned_top_set_nothing_completed_turn1 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turn1_rainbow) or \
            (AMHOT.turned_top_set_nothing_completed_turn2 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turn2_rainbow))):
            if my_SPR_before_any_betting <= 2.5 or higest_SPR_of_other_players_in_pot <= 2.5:
                if not guy_to_right_bet_size:
                    return 'BET', False


        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def turned_nut_straight_on_a_turn(self, no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                      hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                      hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                      my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, am_i_in_position_to_bettor,
                                      higest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot, pos_of_bettor_on_flop,
                                      my_position, in_position):

        # We are in this function if I have nut straight on either turns
        # dec_X10_2024 - scenario2_low_spr_turned_nut_straight_one_board
        if my_SPR_before_any_betting <= 1.5 and higest_SPR_of_other_players_in_pot <= 1.5:
            return 'BET', False

        # two helpers to be used further down below
        straight_completed_on_flop1 = True if AMHOF.is_straight_completed_on_flop1 else False
        straight_completed_on_flop2 = True if AMHOF.is_straight_completed_on_flop2 else False
        straight_completed_on_turn_not_flop1 = True if hand_ratings_turn1_summary.get('shared_nuts') and not straight_completed_on_flop1 else False
        straight_completed_on_turn_not_flop2 = True if hand_ratings_turn2_summary.get('shared_nuts') and not straight_completed_on_flop2 else False

        # See bot_run28 scenario5; nut straight one turn and strong draw on other
        # If I have stronger_draw on one turn and the nut straight on the other.
        if (straight_completed_on_turn_not_flop1 and hand_ratings_turn2_summary.get('stronger_draw')) or\
            (straight_completed_on_turn_not_flop2 and hand_ratings_turn1_summary.get('stronger_draw')):
            return 'BET', True

        # Unlike above, nut straight here MADE ON FLOP, and SAME NUT STRAIGHT ON TURN
        if hand_ratings_turn1_summary.get('shared_nuts') and straight_completed_on_flop1:
            if hand_ratings_turn2_summary.get('strong_backup_hand'):
                # Nicer to call if opp bet on flop; I can rep more if board pairs on nut straight or flush completes!
                # TODO: TO NOTE!!! if SPR >= 3 and you DO NOT have nut nut, and you are IP facing a BET ALWAYS just call
                if extra_information.get('opp_bet_on_flop'):
                    if my_position > extra_information.get('pos_of_bettor_on_flop'):
                        if guy_to_right_bet_size:
                            # I make more money calling
                            return 'CALL', False
                        else:
                            return 'BET', False

            if hand_ratings_turn2_summary.get('weaker_draw'):
                # One hand I have 'nothing' basically; weaker draw so I think play this passively, especially OOP.
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # if I am OOP take free card, my hand isn't very strong
                # unless it was checked on flop?
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Same as second half of the above but turns switched around
        # old_bot_run5_scenario8; nut straight on one turn and something strong on other; this code plays it to perfection.
        if hand_ratings_turn2_summary.get('shared_nuts') and straight_completed_on_flop2:
            if hand_ratings_turn1_summary.get('strong_backup_hand'):
                # TODO: TO NOTE!!! if SPR >= 3 and you DO NOT have nut nut, and you are IP facing a BET ALWAYS just call
                if extra_information.get('opp_bet_on_flop'):
                    if my_position > extra_information.get('pos_of_bettor_on_flop'):  # I love it
                        if guy_to_right_bet_size:
                            # I make more money calling
                            return 'CALL', False
                        else:
                            return 'BET', False

            if hand_ratings_turn1_summary.get('weaker_draw'):
                # One hand I have 'nothing' basically; weaker draw so I think play this passively, especially OOP.
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # if I am OOP take free card, my hand isn't svery strong
                # unless it was checked on flop?
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # bot_run40_scenario6 nut straight with second set on one turn, other turn top two pair second nut flush draw; no straight was completed
        # on this turn on the flop, and I was aggressor on flop -> BET get it in
        # If I have nut straight with decent redraw one turn, and other turn something decent like two pair with flush draw -> GET IT IN
        # dr1_scenario6 nut straight one turn, other turn some straight
        # new_bot_run23_scenario2_5 is running through here, one caveat if both turns' straight complete you want
        # to check that the nums are different in order to get it in, otherwise better to CALL or FOLD to a bet (CALL I reckon too much equity).
        # As someone having two nut straights is not unlikely.
        if (AMHOT.turned_nut_straight_turn1 and (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1 or AMHOT.turned_some_set_turn1) and
                (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2) and (AMHOT.turned_top_two_pair_turn2 or
                    AMHOT.turned_two_pair_with_top_pair_turn2)) or \
            (AMHOT.turned_nut_straight_turn2 and (AMHOT.turned_nut_flush_draw_turn2 or AMHOT.turned_second_nut_flush_draw_turn2 or AMHOT.turned_some_set_turn2) and
                (AMHOT.turned_nut_flush_draw_turn1 or AMHOT.turned_second_nut_flush_draw_turn1) and (AMHOT.turned_top_two_pair_turn1 or
                     AMHOT.turned_two_pair_with_top_pair_turn1)):
            if not AMHOT.nut_straight_nums_made_up_of_all_different_nums_gen:
                if guy_to_right_bet_size:
                    # N.B. Worth reconsidering if this goes wrong, but I am going to continue if ppl three-bet too.
                    # Odds are they have nut straight on both but can come back later if this isn't good, I think it is fine
                    return 'CALL', False
                else:
                    return 'BET', False
            else:
                # nut straights completed by different nums on turns
                return 'BET', False

        # Continuation from above, I think if it was checked on the flop or I was aggressor, and I have nut straight and strong_backup_hand
        # this is like top two pair or any set etc. Then I should get it in too
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if ((straight_completed_on_turn_not_flop1 or straight_completed_on_flop1) and hand_ratings_turn2_summary.get('strong_backup_hand')) or \
                ((straight_completed_on_turn_not_flop2 or straight_completed_on_flop2) and hand_ratings_turn1_summary.get('strong_backup_hand')):
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    # I changed it from calling here if I am IP to bettor to getting it in
                    return 'BET', True

        # Similar to above; made nut straight on turn with strong backup hand
        if ((straight_completed_on_turn_not_flop1 and hand_ratings_turn2_summary.get('strong_backup_hand')) or
           (straight_completed_on_turn_not_flop2 and hand_ratings_turn1_summary.get('strong_backup_hand'))):
            if in_position:
                # Not sure what to differentiate, my hand is too strong to do anything but get it in.
                if extra_information.get('opp_bet_on_flop') and has_it_been_three_bet and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    # Only scenario I can think of folding; because here I could be getting rolled if opp has top set on other board and a draw on board where I have nut straight
                    # return 'FOLD', False
                    # Nope, I think it's still a BET and get it in
                    # TODO: come back later but I think getting it in here is fine
                    return 'BET', True
                return 'BET', True

        # bot_run42_scenario5 nut straight one turn and some set with inside straight draw on other turn
        # TODO: dr17_scenario3; should be FOLDING. Actually NOT sure, just a cooler tbh.
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_some_set_turn2 and (AMHOT.turned_inside_straight_draw_turn2 or AMHOT.turned_any_straight_draw_turn2)) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_some_set_turn1 and (AMHOT.turned_inside_straight_draw_turn1 or AMHOT.turned_any_straight_draw_turn1)):
            return 'BET', True

        # Nut wrap on rainbow board is rated weaker_draw, which is right on the turn with one card to come
        # but if I have nut straight one turn and nut wrap other, I think it's worth a raise!- as opp may not have nut straight
        # bot_run47_scenario1, especially if nut straight was not there on flop OR flop was checked
        if (straight_completed_on_turn_not_flop1 and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turn2_rainbow) or \
            (straight_completed_on_turn_not_flop2 and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turn1_rainbow):
            if guy_to_right_bet_size and my_position > extra_information.get('pos_of_bettor_on_flop') and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                return 'CALL', True
            return 'BET', True

        # bot_run97_scenario4 nut straight one turn CLOSED (wasn't there on flop) other turn I have
        # some flush draw with set on straight completed turn.
        # But I'd 100% would like to get this in
        # TODO: perhaps add EITHER i was aggressor on flop/no aggressor OR straight is completed on other turn where I don't have nut straight
        if (straight_completed_on_turn_not_flop1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.turned_some_flush_draw_on_turn2 and AMHOT.turned_some_set_turn2) or \
                (straight_completed_on_turn_not_flop2 and AMHOT.open_or_closed_straight_turn2 == 'C' and AMHOT.turned_some_flush_draw_on_turn1 and AMHOT.turned_some_set_turn1):
            return 'BET', False

        # bot_run23_recent_scenario8 hit AKQJ10 nut straight on turn wasn't there on flop; and nut flush draw.
        # other turn straight completed where I have higher than 10 flush draw (and inside straight draw to the nuts)
        if not AMHOF.is_straight_completed_on_flop1 and not AMHOF.is_straight_completed_on_flop2:
            if (AMHOT.AKQJ10_nut_straight_in_my_hand_turn1 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_flush_draw_above_ten_turn2) or \
                (AMHOT.AKQJ10_nut_straight_in_my_hand_turn2 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_flush_draw_above_ten_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # Don't think I'm ever folding?
                    return 'CALL', False

        # bot_run110_scenario3 nut straight closed with flush redraw, and other board I have wrap (flop was rainbow but turn not so much)
        # Since I am getting in make sure flush is above 10.
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_flush_draw_above_ten_turn1 and AMHOF.is_flop2_rainbow and AMHOT.turned_nut_wrap_draw_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_flush_draw_above_ten_turn2 and AMHOF.is_flop1_rainbow and AMHOT.turned_nut_wrap_draw_turn1):
            if guy_to_right_bet_size and my_position > extra_information.get('pos_of_bettor_on_flop') and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                return 'CALL', False
            return 'BET', True

        # new_bot_run13_scenario7; AKQJ10 straight, other turn straight completed on turn and I have set.
        # neither straights were completed on the flop, and it was checked round on the flop.
        # highest SPR is 5; I should get it in, because if I call, it leaves SPR <= 1 on the river.
        if extra_information.get('checked_on_flop') and not AMHOF.is_straight_completed_on_flop1 and not AMHOF.is_straight_completed_on_flop2:
            if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_some_set_turn2 and not AMHOT.did_flush_completed_on_turn2) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_some_set_turn1 and not AMHOT.did_flush_completed_on_turn1):
                # Check nut straights are different
                if AMHOT.nums_completing_nut_straight_on_turns_different:
                    if higest_SPR_of_other_players_in_pot <= 6.5 or my_SPR_before_any_betting <= 6.5:
                        return 'BET', True

        # same as above nut straight MADE ON TURN, but with weaker draw
        if (straight_completed_on_turn_not_flop1 and hand_ratings_turn2_summary.get('weaker_draw')) or \
                (straight_completed_on_turn_not_flop2 and hand_ratings_turn1_summary.get('weaker_draw')):
            if in_position:
                # position is crucial, esp when my hand is more vulnerable.
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # TODO: come back to the below, I do not love it but I think it is okay
                # I am OOP here so dangerous
                # Check and take free river, unless I was aggressor on flop?
                if extra_information.get('i_bet_on_flop'):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if guy_to_right_bet_size and am_i_in_position_to_bettor and not has_it_been_three_bet:
                    return 'CALL', False
                # TODO: One more to MAYBE add, I am oop someone in position to me bets and it was checked on flop, or opp bet on flop?

        # new_bot_run20 scenario9
        # I have nut straight on one turn from flop nothing changed
        # turned some straight on other turn when nothing completed on flop
        # Opponent was aggresor on flop and I am IP to them
        # I should 100% get it in on the turn
        # TODO: check that the straights are not completed by the same cards****
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.turned_some_straight_turn2 and AMHOF.nothing_completed_flop2) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.turned_some_straight_turn1 and AMHOF.nothing_completed_flop1):
            return 'BET', True

        # SEMI-BLUFF
        # I have nut straight on one turn made on the TURN, and nothing on other turn;
        if straight_completed_on_turn_not_flop1 or straight_completed_on_turn_not_flop2:
            # I AM IP
            if in_position:
                if (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    if guy_to_right_bet_size and not has_it_been_three_bet:  # bluff catcher, could fold to make it easier, esp since I have nothing on other turn
                        return 'CALL', False
                if extra_information.get('checked_on_flop'):
                    if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:
                        return 'BET', False
            # I am OOP; I'm confident folding here OOP if right, I am getting chopped most likely with nothing on other board facing a BET
            # Can balance this with me Check raises so giving up here isn't the worst

        # bot_run63_scenario1 I have nut straight on flop and turn was checked on flop
        # on other turn I have straight_draw_to_non_nut_straight straight completed and a flush draw.
        # Someone bet, I should call at the very least
        # TODO: check that both straights aren't similar or I could be getting rolled!***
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
        # Logic is that I have the nuts and a draw; and good chance no one made straight on other board
        # TODO: MAYBE; check that the two straights are made up of the same/similar cards, otherwise more likely for opp to have nut straight on both
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.not_obvious_straight_completed_on_turn2 and AMHOT.turned_some_set_turn2) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.not_obvious_straight_completed_on_turn1 and AMHOT.turned_some_set_turn1):
            return 'BET', False

        # bot_run103_scenario5 I have nut straight closed with either top set or nut flush draw one flop
        # Importantly I did not have straight on flop, but there was a straight on the flop
        # Other flop nothing is completed
        if (AMHOF.is_straight_completed_on_flop1 and not AMHOF.flopped_nut_straight_flop1 and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and
            (AMHOT.turned_top_set_turn1 or AMHOT.turned_nut_flush_draw_turn1) and AMHOT.nothing_completed_turn2) or \
            (AMHOF.is_straight_completed_on_flop2 and not AMHOF.flopped_nut_straight_flop2 and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and
             (AMHOT.turned_top_set_turn2 or AMHOT.turned_nut_flush_draw_turn2) and AMHOT.nothing_completed_turn1):
            if not guy_to_right_bet_size and (extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop')):
                return 'BET', False
            else:
                # My hand not so strong since nothing on other board even though it's not completed
                # but I am IP; fold if OOP likely getting rolled / better situations to play
                if am_i_in_position_to_bettor:
                    return 'CALL', False

        # SEMI-BLUFF BLANKET - if I hit nut straight closed on the turn, other board not paired and no flush completed
        # bot_run120_scenario2 checked on flop and checked to me on turn OOP multi-way
        # I have nut straight closed and some flush draw on other turn
        # Nut straight closed is enough to BET
        if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2) or \
                    (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2 == 'C' and not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Blanket SEMI-bluff if I am in position and have any nut straight, and everyone has checked -> BET
        # Other board either dry or draw heavy
        if (AMHOT.turned_nut_straight_turn1 and (AMHOT.turn2_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn2) == 2)) or \
                (AMHOT.turned_nut_straight_turn2 and (AMHOT.turn1_rainbow or len(AMHOT.list_of_nut_flush_draw_num_suit_on_turn1) == 2)):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run4_scenario1 turned nut straight on turn wasn't there on flop
        # flop checked around. Other turn nothing completed and I have two pair with top pair.
        # N.B. there are better spots for raising a BET, so just call. Initially I was going to raise here
        # TODO: exact same scenario new_bot_run14_scenario1; note that the turned_two_pair_with_top_pair_turn is True even if
        #   a straight is completed on that turn! But I suppose the check on the flop helps. In this scenario the straight does indeed complete
        #   to add more about what I had on flop; I had top pair that was on both flops and nothing completed on flops.
        #   CONSIDER SPLITTING OUT THE BELOW? ; I started but goes too deep into the weeds.
        if (not AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.turned_two_pair_with_top_pair_turn2) or \
            (not AMHOF.is_straight_completed_on_flop2 and AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.turned_two_pair_with_top_pair_turn1):
            if extra_information.get('checked_on_flop'):
                if am_i_in_position_to_bettor:
                    if not has_it_been_three_bet:
                        # It had raise but prefer only raising if I have set, or something stronger than two pair
                        # unless SPR is lower, then fine
                        return 'CALL', False
                else:
                    if my_SPR_before_any_betting <= 5 or higest_SPR_of_other_players_in_pot <= 5:
                        return 'BET', False
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # someone could have top set on other board so be careful, since my two pair may be dominated
                if not guy_to_right_bet_size:
                    if in_position:
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # new_bot_run23_scenario2;
        # nut straight one turn, other turn inside straight draw to nuts and
        # second nut flush draw on both turns.
        # In this case the same num makes up both nut straights;
        # if this wasn't the case and i have something made on turn where I
        # don't have straight like overpair or any two pair with the second nut flush draw + inside straight draw
        # then I would RAISE, otherwise just CALL
        # SPR in this case is very high
        # ************
        # N.B. can make this a 'catch-all' where I have nut straight on one turn, and SPR is high
        # ************
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.turned_flush_draw_above_ten_turn2 and (
                AMHOT.turned_overpair_to_any_turn2 or AMHOT.turned_any_two_pair_in_my_hand_turn2 or AMHOT.turned_any_straight_draw_turn2 or AMHOT.turned_inside_straight_draw_turn2)) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.turned_flush_draw_above_ten_turn1 and (
                    AMHOT.turned_overpair_to_any_turn1 or AMHOT.turned_any_two_pair_in_my_hand_turn1 or AMHOT.turned_any_straight_draw_turn1 or AMHOT.turned_inside_straight_draw_turn1)):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet and my_SPR_before_any_betting >= 6:
                    return 'CALL', False
            else:
                if in_position:
                    return 'BET', False

        # new_bot_run16_scenario7;
        # i turned AKQJ10 nut straight closed, which wasn't there on flop
        # other flop I have two pair with nut flush draw (had this on the flop actually), but even if I turn it I would play the same
        if (AMHOT.turned_nut_straight_turn1 and AMHOT.open_or_closed_straight_turn1=='C' and not AMHOF.flopped_nut_straight_flop1 and
            AMHOT.turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn2 and AMHOT.turned_nut_flush_draw_turn2) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOT.open_or_closed_straight_turn2=='C' and not AMHOF.flopped_nut_straight_flop2 and
                AMHOT.turned_nut_flush_draw_any_two_pair_with_any_with_straight_compl_turn1 and AMHOT.turned_nut_flush_draw_turn1):
            return 'BET', False

        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def straight_completed_on_turn(self, no_players_to_act_ahead_of_me, extra_information,
                                    guy_to_right_bet_size, hand_ratings_turn1_summary,
                                    hand_ratings_turn2_summary, hit_anything_rated_turn1,
                                    hit_anything_rated_turn2, AMHOF, AMHOT,
                                    my_SPR_before_any_betting, no_players_in_pot,
                                    has_it_been_three_bet, am_i_in_position_to_bettor,
                                    higest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot, chips_detection, 
                                    my_position, in_position, turned_something_weak_turn1,turned_something_weak_turn2,
                                    lowest_spr_of_bettors_and_callers=None, highest_spr_of_bettors_and_callers=None):

        # bot_run47_scenario9 SPR <= 2.5; I was aggressor on flop
        # I have set with some flush draw (non-obv str8 completed) one turn, other turn I turned some straight nut flush draw
        # TODO: if it is multi-way getting it in is not so ideal as I have a draw on both turns potentially, but heads up for sure get it in
        # OR if I am in position and it is checked to me then BET.
        # AFTER THE ABOVE, another scenario dr17 scenario4; top set on flop became second set nothing completed on turn
        # hit second nut straight on other board with second nut flush draw. SPR opp 3.1, mine is about 10 -> SHOULD DEFO BET and it is.
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.not_obvious_straight_completed_on_turn1 and AMHOT.turned_some_set_turn1 and AMHOT.turned_some_flush_draw_on_turn1 and
                AMHOT.turned_some_straight_turn2 and AMHOT.turned_second_nut_flush_draw_turn2) or \
                (AMHOT.not_obvious_straight_completed_on_turn2 and AMHOT.turned_some_set_turn2 and AMHOT.turned_some_flush_draw_on_turn2 and
                 AMHOT.turned_some_straight_turn1 and AMHOT.turned_second_nut_flush_draw_turn1):
                if no_players_in_pot == 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # Do I ever fold heads up?
                        # if stacks are huge, there is still potential (but unlikely that I am no good if he has nut straight, and top set)
                        # TODO: add that if it has been 3-bet and SPR are huge there is argument for folding.
                        # HOWEVER I should NOT be running bot on those SPR, I should leave table once stack built up to that amount
                        return 'CALL', False
                # I am IP
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
                        if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                            return 'CALL', False
                        # Do I ever fold to just a BET? Don't think so
                        if not has_it_been_three_bet:
                            return 'CALL', False
                else:
                    # Don't think I'm folding; actually if there are players behind me, maybe
                    # in case of raise. For now call.
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # Quite specific scenario
        # new_bot_run30 scenario9
        # I was aggressor on flop, on turn I am IP and checked to me
        # On flop I have top two pair on dry flop, other flop I have ANY set and ANY flush draw
        # On turn both straights completed, the one where I have two pair on dry flop, it is closed straight and 3 straight blockers of same card accounted for
        # on other turn I have set and flush draw and straight completed (closed)
        if extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_some_flush_draw_on_turn1 and AMHOT.turned_some_set_turn1 and not (AMHOT.did_flush_completed_on_turn1 and AMHOT.did_board_pair_on_turn1) and
                AMHOT.turned_top_two_pair_turn2 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.dry_flop2 and AMHOT.three_same_num_straight_blockers_accounted_for_turn2) or \
                (AMHOT.turned_some_flush_draw_on_turn2 and AMHOT.turned_some_set_turn2 and not (AMHOT.did_flush_completed_on_turn2 and AMHOT.did_board_pair_on_turn2) and
                    AMHOT.turned_top_two_pair_turn1 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.dry_flop1 and AMHOT.three_same_num_straight_blockers_accounted_for_turn1):
                if my_SPR_before_any_betting <= 5:
                    if no_players_in_pot <= 3:
                        return 'BET', False
                else:
                    if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                        return 'BET', False

        # bot_run23_scenario6 I was aggressor on flop heads up, checked to me on turn.
        # I had top two pair on flop and still on turn (above 10, A or K as top card) with second nut flush draw; same on turn
        # on other flop non-obv straight completed, and I now have second nut flus draw and inside straight draw to the nuts on that turn.
        # SPR is just above 3 for both of us -> BET
        # N.B. afterwards I'm not sure if non-obvious straight completed; it's weird it is obvious but it's not at the same time, so leave this condition out.
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if (AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn1 and AMHOT.turned_second_nut_flush_draw_turn1 and
                AMHOT.turned_inside_straight_draw_turn2 and AMHOT.turned_second_nut_flush_draw_turn2) or \
                (AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn2 and AMHOT.turned_second_nut_flush_draw_turn2 and
                 AMHOT.turned_inside_straight_draw_turn1 and AMHOT.turned_second_nut_flush_draw_turn1):
                if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                    if my_SPR_before_any_betting >= 2.5 and higest_SPR_of_other_players_in_pot >= 2.5:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        # TODO: not sure if he bets if I should continue. Shallower SPR yes? With SPR of 3 and straight completed and he's betting he has to have nut straight
                        # And SPR of 3 is enough to FOLD (I think)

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
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet and am_i_in_position_to_bettor:
                        return 'CALL', False
                    # TODO: if we are here it is multi-way and it has been three-bet, likely someone has nut straight so let it fold.
            else:
                if extra_information.get('i_bet_on_flop') or extra_information.get('opp_bet_on_flop'):
                    # See description above why it is important for someone to have BET on the flop.
                    # Makes having the nut straight far less likely if there is a bet and a call.
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # Otherwise if it was checked on flop, and I am OOP take a free card.
                if not has_it_been_three_bet and am_i_in_position_to_bettor:
                    return 'CALL', False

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
                        if in_position:
                            if not guy_to_right_bet_size:
                                return 'BET', False
                            else:
                                # I have set on both flops and a flush draw on one, too much equity to fold,
                                # even if I am OOP to bettor?
                                if not has_it_been_three_bet:
                                    return 'CALL', False
                    # Here i have sets only on both turns, no flush draw
                    # Not a lot of equity 20% each flop -> 40% together
                    if AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2:
                        if in_position:
                            # TODO: consider taking free card? - but BET is not bad since checked on flop and turn
                            # And I am IP
                            if not guy_to_right_bet_size:
                                return 'BET', False

        # bot_run103 top set on both turns, BET but not 3-bet, SPR of myself and opp >= 3
        if AMHOT.turned_top_set_turn1 and AMHOT.turned_top_set_turn2:
            # Can add something here that if lots of players in the pot (you know if you compare total_pot with pot, then worth calling)
            # you have 20% equity on both boards, so maybe not, unless 4 ways?
            # TODO: does lowest make sense here or should it be highest or both?
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 3 and (lowest_spr_of_bettors_and_callers >= 3 or highest_spr_of_bettors_and_callers >= 3):
                    return 'CALL', False
            # If checked to me taking free card is best

        # SEMI BLUFF
        # bot_run42 scenario3 I flopped set on a closed straight completed board, and was aggressor on flop
        # nothing completed on other turn from flop
        # N.B. multi-way I much prefer taking free card, but heads up I don't hate a semi-bluff
        # Equity wise I am extremely slim
        if AMHOF.flopped_set_flop1_completing_closed_straight_flop2:
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                if (higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (
                        higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                    if not guy_to_right_bet_size:
                        if AMHOT.nothing_completed_turn1 or (
                                not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2):
                            return 'BET', False
                    else:
                        if not guy_to_right_bet_size:
                            if AMHOT.nothing_completed_turn1 and (
                                    not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2):
                                return 'BET', False

        if AMHOF.flopped_set_flop2_completing_closed_straight_flop1:
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    if AMHOT.nothing_completed_turn2 or (
                            not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                        return 'BET', False
            else:
                if not guy_to_right_bet_size:
                    if AMHOT.nothing_completed_turn2 and (
                            not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1):
                        return 'BET', False

        # dr3_scenario5; some straight completed one turn, other turn I have AKQJ10 wrap and nut flush draw noth completed
        # SPR of everyone is >= 4 checked to me, and I am last to act -> BET as semi-bluff
        if (AMHOT.did_straight_complete_on_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turned_nut_flush_draw_turn2) or \
                (AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_flush_draw_turn1):
            if my_SPR_before_any_betting >= 4 and lowest_SPR_of_other_players_in_pot >= 4:
                if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:
                    return 'BET', False

        # bot_run23_scenario1 open straight completed on rainbow turn, I have open-ended nut straight draw.
        # Other turn I have three pairs (not top pair) with baby flush.
        # SPR's are quite high and we are short-handed 3-ways.
        # my spr is about 9, but can code about 6 for a call.
        if (AMHOT.open_or_closed_straight_turn1=='O' and AMHOT.turned_nut_straight_draw_turn1 and AMHOT.turn1_rainbow and
                AMHOT.turned_any_two_pair_in_my_hand_turn2 and AMHOT.turned_some_flush_draw_on_turn2) or \
            (AMHOT.open_or_closed_straight_turn2=='O' and AMHOT.turned_nut_straight_draw_turn2 and AMHOT.turn2_rainbow and
                AMHOT.turned_any_two_pair_in_my_hand_turn1 and AMHOT.turned_some_flush_draw_on_turn1):
            if my_SPR_before_any_betting >= 6 and no_players_in_pot <= 3: # no need to check other's SPR as long as mine is high enough?
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
        # Exactly same as above, but I have nut wrap instead of just flush draw!
        if (AMHOT.open_or_closed_straight_turn1=='O' and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turn1_rainbow and
                AMHOT.turned_any_two_pair_in_my_hand_turn2 and AMHOT.turned_some_flush_draw_on_turn2) or \
            (AMHOT.open_or_closed_straight_turn2=='O' and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turn2_rainbow and
                AMHOT.turned_any_two_pair_in_my_hand_turn1 and AMHOT.turned_some_flush_draw_on_turn1):
            if my_SPR_before_any_betting >= 6: # no need to check other's SPR as long as mine is high enough?
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # SIMILAR to above but I have nut flush draw as well
        # snips_scenario6; straight completed, and I have nut straight draw 6 8 9 and I Have 10 11 with nut flush draw
        # other board I have two pair above 10, one which is A on rainbow
        # FULL RING I AM OOP, it was checked on the flop
        if (AMHOT.open_or_closed_straight_turn1 == 'O' and AMHOT.turned_nut_straight_draw_turn1 and AMHOT.turned_nut_flush_draw_turn1 and
            AMHOT.turned_top_two_pair_above_ten_turn2 and AMHOT.turn2_nums[0] == 14 and AMHOT.turn2_rainbow and AMHOT.nothing_completed_turn2) or \
            (AMHOT.open_or_closed_straight_turn2 == 'O' and AMHOT.turned_nut_straight_draw_turn2 and AMHOT.turned_nut_flush_draw_turn2 and
                AMHOT.turned_top_two_pair_above_ten_turn1 and AMHOT.turn1_nums[0] == 14 and AMHOT.turn1_rainbow and AMHOT.nothing_completed_turn1):
            if extra_information.get('checked_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # TODO: if considering calling a 3-bet you want to check it leaves an SPR of 1 at least on the river
                    #   of it more than one player in pot.
                    #   Why I like calling is likely someone has nut straight, which I am rolling, as my hand is likely good on other turn.
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # See the end of the TODO above
                        return 'CALL', False


        # bot_run24_recent scenario2 nut flush draw both flops, and open-ended nut straight draw on of the turn.
        # Calling regardless of SPR? - I have 37%ish equity; in this scenario it has been 3-bet.
        if AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2 and \
                (AMHOT.turned_nut_straight_draw_turn1 or AMHOT.turned_nut_straight_draw_turn2):
            if guy_to_right_bet_size:
                return 'CALL', False
            else:
                # Checked on flop or I am IP, and it was checked to me
                if extra_information.get('checked_on_flop') or (
                        (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                        no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0)):
                    return 'BET', False


        # bot_run20_recent_scenario1 nut flush draw inside straight draw (and am blocking two of the straight completing cards).
        # Other turn I had top set on flop, and some straight completed on turn.
        # I was aggressor on flop.
        # (N.B. IMPORTANT, I am only looking at the first 3 cards to make the straight, if it's lower 3 it won't be covered here)
        # in this way I check and ensure same nut straight on flop and turn, which is important.
        # If heads up and SPR >= 2 for both myself and opp -> BET.
        if (AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_inside_straight_draw_turn1 and AMHOT.three_same_num_straight_blockers_accounted_for_turn1 and
            AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOT.not_obvious_straight_completed_on_turn2) or \
            (AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_inside_straight_draw_turn2 and AMHOT.three_same_num_straight_blockers_accounted_for_turn2 and
             AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOT.not_obvious_straight_completed_on_turn1):
            if no_players_in_pot == 2 and not guy_to_right_bet_size:
                if my_SPR_before_any_betting >= 2 and higest_SPR_of_other_players_in_pot >= 2:
                    return 'BET', False

        # new_coord_bot_run1_scenario4
        # I was aggressor on flop and I am IP to bettor on turn
        # I have top two pair with nut wrap (either rainbow flop or nut flush draw which is what I have in game).
        # Opp bets, I should be CALLING.
        if extra_information.get('i_bet_on_flop') and am_i_in_position_to_bettor:
            if (AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn1 and AMHOT.turned_nut_wrap_draw_turn1 and (
                    AMHOT.turn1_rainbow or AMHOT.turned_nut_flush_draw_turn1) and AMHOT.is_flush_draw_on_turn2) or \
                (AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn2 and AMHOT.turned_nut_wrap_draw_turn2 and (
                        AMHOT.turn2_rainbow or AMHOT.turned_nut_flush_draw_turn2) and AMHOT.is_flush_draw_on_turn1):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # SEMI-BLUFF / EQUITY
        # new_bot_run8_scenario2 continuation from flop scenario2
        # straight completed on flop and I have flush draw above 10 and middle set, I was aggressor on flop
        # other board I have 'top' set nothing completed
        # On turn nothing changed on the straight completed board, and other board straight completed but I have flush draw on it now
        # Or if nothing completed and I just have set on other board -> BET in both cases; and happy to get it in.
        if extra_information.get('i_bet_on_flop') or (no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size):
            if (AMHOT.turned_flush_draw_above_ten_turn1 and AMHOT.turned_some_set_turn1 and AMHOT.turned_some_set_turn2 and (
                AMHOT.nothing_completed_turn2 or (AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_some_flush_draw_on_turn2)
            )) or \
                (AMHOT.turned_flush_draw_above_ten_turn2 and AMHOT.turned_some_set_turn2 and AMHOT.turned_some_set_turn1 and (
                    AMHOT.nothing_completed_turn1 or (AMHOT.did_straight_complete_on_turn1 and AMHOT.turned_some_flush_draw_on_turn1)
                )):
                return 'BET', False

        # SIMILAR TO ABOVE but not as strong
        # new_bot_run20_scenario6 I have top set one turn noth complete
        # and straight completed on the other wasn't there on flop
        # it is short-handed and was checked on flop and I am IP.
        # TODO: should I bet even if I am first to act? we are only 3 players
        if extra_information.get('checked_on_flop') and no_players_in_pot <= 3:
            if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and not AMHOF.is_straight_completed_on_flop2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and not AMHOF.is_straight_completed_on_flop1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run4 two pair with top pair both turns, checked on flop and turn and I am IP full-ring.
        # One turn straight completed (I don't have it), other turn nothing completed -> BET
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if in_position:
                if AMHOT.turn1_nums[0] == AMHOT.turn2_nums[0] and AMHOT.turn1_nums[0] in self.num_list:
                    if AMHOT.turned_two_pair_with_top_pair_turn1 and AMHOT.turned_two_pair_with_top_pair_turn2:
                        if (AMHOT.did_straight_complete_on_turn1 and not AMHOF.is_straight_completed_on_flop1) or \
                            (AMHOT.did_straight_complete_on_turn2 and not AMHOF.is_straight_completed_on_flop2):
                            if not guy_to_right_bet_size:
                                return 'BET', False

        # new_bot_run5_scenario1 I am OOP heads up
        # I had top set on the flop, which is second set on turn nothing completed.
        # Other board I had inside-straight draw on a closed straight completed board (I'm blocking two straight nums)
        # I was aggressor on flop, and SPR of 2.5 on the turn -> BET.
        # TODO: (Don't think SPR matters? - if I get raised then I can consider folding); add later if we come to this
        if extra_information.get('i_bet_on_flop') and no_players_in_pot == 2:
            if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOT.nothing_completed_turn1 and AMHOF.is_straight_completed_on_flop2 and AMHOT.did_straight_complete_on_turn2) or \
               (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOT.nothing_completed_turn2 and AMHOF.is_straight_completed_on_flop1 and AMHOT.did_straight_complete_on_turn1):
               if not guy_to_right_bet_size:
                   return 'BET', False


        # new_bot_run5_scenario6 I am OOP heads up
        # checked on the flop, I hit top set nothing completed, and other board closed straight completed;
        # the card that completes the straight is the top set that I have
        # I should BET IP full ring or heads up. even OOP I would bet actually.
        # IP I would bet OOP if checked on flop.
        if in_position or (
                extra_information.get('checked_on_flop') or (no_players_in_pot==2 and no_players_to_act_ahead_of_me == 0)):
            if ((AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_some_set_turn1) and AMHOT.three_same_num_straight_blockers_accounted_for_turn2) or \
                ((AMHOT.turned_top_set_nothing_completed_turn2 or AMHOT.turned_some_set_turn2) and AMHOT.three_same_num_straight_blockers_accounted_for_turn1):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run15_scenario4 We are short-handed (but with my SPR <=1.5 I would play like this with full-ring)
        # I was aggressor on flop with second set (K), on the turn I have nut flush draw too, but
        # code up rainbow turn.
        # Other flop and turn I have open-ended straight draw on straight completed flop.
        # I am last to act.
        # TODO: later consider if SPR is higher, there is definitely argument for checking IP
        # because if you get check raised, you are in trouble; unless you have open-ended
        # straight draw with some flush draw on other turn, then don't mind
        if extra_information.get('i_bet_on_flop'):
            if (AMHOF.flopped_what_set_flop1=='middle' and AMHOT.turned_some_set_turn1 and AMHOF.flopped_any_straight_draw_straight_completed_flop2) or \
                (AMHOF.flopped_what_set_flop2=='middle' and AMHOT.turned_some_set_turn2 and AMHOF.flopped_any_straight_draw_straight_completed_flop1):
                if my_SPR_before_any_betting <= 2 or higest_SPR_of_other_players_in_pot <= 2:
                    # SPR too low to do anything else
                    return 'BET', False
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    # TODO: come back higher SPR what to do, not so obvious and more things to consider
                    # else:
                    #     if not has_it_been_three_bet:
                    #         return 'CALL', False

        # new_bot_run22_scenario5
        # I was aggressor on flop, last to act, checked to me.
        # I have non-nut straight one turn
        # Other one I have nut flush draw, top two pair and any straight/wrap draw (in this case nut straight second nut wrap draw)
        if extra_information.get('i_bet_on_flop'):
            if no_players_to_act_ahead_of_me == 0:
                if (not AMHOF.is_straight_completed_on_flop1 and AMHOT.turned_some_straight_turn1 and
                    AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn2 and
                        AMHOT.turned_any_straight_draw_turn2 and
                    # Where I have straight check either flush draw on flop OR two of the nut straight cards blocked.
                    (AMHOF.is_flush_draw_on_flop1 or AMHOT.two_same_nut_straight_blockers_accounted_for_turn1)
                ) or \
                    (not AMHOF.is_straight_completed_on_flop2 and  AMHOT.turned_some_straight_turn2 and (
                        AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn1 and (
                            AMHOT.turned_any_straight_draw_turn1 and
                    (AMHOF.is_flush_draw_on_flop2 or AMHOT.two_same_nut_straight_blockers_accounted_for_turn2)
                    ))):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            # TODO: consider 3-bet I'm sure I need to call, I am 99% sure I am good on non-completed turn for now
                            return 'CALL', False
            else:
                # TODO: add below if I am in position to bettor? Or if more than one person in pot
                #   this is a weak position to be in if you are OOP to bettor. Easier to FOLD if awkward SPR.
                if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 5:
                    return 'CALL', False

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

        # SIMILAR-ish but different from above I have top two pair above ten instead of set and some (non-obvious straight completed)
        # old_bot_run5_scenario5; not sure who was aggressor on flop because I intervenes and min raised it when someone bet
        # Let's say checked on flop or I was aggressor on flop
        # I hit second nut straight one turn (only 2 straights possible) it is closed straight AND I have nut flush draw.
        if (AMHOT.turned_second_nut_straight_turn1 and len(AMHOT.two_card_combi_completing_straight_on_turn1) == 2 and AMHOT.turned_nut_flush_draw_turn1 and
            AMHOT.turned_top_two_pair_above_ten_turn2 and AMHOT.not_obvious_straight_completed_on_turn2) or \
            (AMHOT.turned_second_nut_straight_turn2 and len(AMHOT.two_card_combi_completing_straight_on_turn2) == 2 and AMHOT.turned_nut_flush_draw_turn2 and
                AMHOT.turned_top_two_pair_above_ten_turn1 and AMHOT.not_obvious_straight_completed_on_turn1):
            if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False

        # BLUFF-CATCHER in some ways, but also equity
        # bot_run21_1 scenario2 I have second nut straight from flop (and top set), flop was checked around, it is full-ring and I am last to act.
        # On other flop/turn I have open-ended straight draw to nut AKQJ10 straight, but also wrap (Q K on turn and I have 11 10 9)
        # In this situation, as long as other turn is not completed I would call a BET from anyone, especially with top set.
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_second_nut_straight_turn1 and AMHOF.flopped_second_nut_straight_flop1 and AMHOT.turned_nut_straight_draw_turn2) or \
                    (AMHOT.turned_second_nut_straight_turn2 and AMHOF.flopped_second_nut_straight_flop2 and AMHOT.turned_nut_straight_draw_turn1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
                # I am OOP, be a bit more careful
                else:
                    if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                        return 'CALL', False

        # snips2_scenario3; heads up OOP, checked on flop
        # I turned second nut straight on closed straight; other turn nothing completed I have nut open-ended straight draw (on rainbow in this case turn)
        # SPR is >= 6 for both of us
        # TODO: add 'weaker/nut draw' ratings for other board. NEED TO CHANGE WEAKER_DRAW TO NUT DRAWS.
        if (AMHOT.turned_second_nut_straight_turn1 and not AMHOF.is_straight_completed_on_flop1 and AMHOT.open_or_closed_straight_turn1=='C' and AMHOT.turned_nut_straight_draw_turn2) or \
            (AMHOT.turned_second_nut_straight_turn2 and not AMHOF.is_straight_completed_on_flop2 and AMHOT.open_or_closed_straight_turn2=='C' and AMHOT.turned_nut_straight_draw_turn1):
            # I'd run this IP too of course, so no need to code up position in this case
            if extra_information.get('checked_on_flop') and no_players_in_pot == 2:
                if my_SPR_before_any_betting >= 5 or higest_SPR_of_other_players_in_pot >= 5:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run22_scenario1
        # I have two nut straight blockers on the flop (only one straight avail) and another one is on other flop
        # I have second set on other turn nothing completed (two flush draws though).
        # On the turn where straight completed I have second nut straight (there are only two straights)
        # I 99% have the best hand on the straight turn and other one where I have set most likely best
        # since it wasn't bet on flop- it was min bet actually.
        # SPR is high, like 8+ for everyone, but let's say >= 5 for me
        if (AMHOT.three_same_num_straight_blockers_accounted_for_turn1 and AMHOT.turned_second_nut_straight_turn1 and
                AMHOT.turned_some_set_turn2 and AMHOT.nothing_completed_turn2) or \
            (AMHOT.three_same_num_straight_blockers_accounted_for_turn2 and AMHOT.turned_second_nut_straight_turn2 and
                AMHOT.turned_some_set_turn1 and AMHOT.nothing_completed_turn1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO: come back to the below 3-bet and just bet even, in this scenario just want to cover me betting
                if not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run16_scenario3;
        # turned second nut straight one turn other turn any straight; on turn with any straight I am blocking two of the nut straight cards;
        # AND both straights are closed.
        if AMHOT.open_or_closed_straight_turn1 == 'C' and AMHOT.open_or_closed_straight_turn2 == 'C':
            if (AMHOT.turned_second_nut_straight_turn1 and AMHOT.turned_some_straight_turn2 and AMHOT.two_same_nut_straight_blockers_accounted_for_turn1) or \
                    (AMHOT.turned_second_nut_straight_turn2 and AMHOT.turned_some_straight_turn1 and AMHOT.two_same_nut_straight_blockers_accounted_for_turn2):
                if not guy_to_right_bet_size and extra_information.get('checked_on_flop'):
                    return 'BET', False

        # old_bot_run7_scenario1; heads up IP, opp aggressor on flop
        # On flop one straight completed closed with flush draw on it which I did not have - I had top set
        # other flop nothing completed I turned second set with flush draw (baby)
        # Opp bets again with SPR of 5-6, I should for sure call
        # N.B. what helps is that there is a flush draw (two actually where flop had straight completed)
        if no_players_in_pot == 2 and in_position and extra_information.get('opp_bet_on_flop'):
            if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_what_set_flop1=='top' and AMHOT.turned_some_set_turn2 and (
                    AMHOT.turned_some_flush_draw_on_turn1 or AMHOT.turned_some_flush_draw_on_turn2)) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_what_set_flop2=='top' and AMHOT.turned_some_set_turn1 and (
                    AMHOT.turned_some_flush_draw_on_turn2 or AMHOT.turned_some_flush_draw_on_turn1)):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet and my_SPR_before_any_betting >= 3:
                        return 'CALL', False

        # new_bot_run20 very specific scenario heads up
        # I was aggressor on flop, and IP.
        # On turn I have top pair with nut flush draw, and 4 overcards that do not complete any straight
        # Other turn I have two pair with top pair and the nut wrap, rainbow turn (even non-rainbow is fine so don't code it)
        # Checked to me on the turn and SPR is about 3-4 for both of us
        # even OOP I would play like this if I was aggressor on flop? I think so?
        if no_players_in_pot == 2 and in_position and extra_information.get('i_bet_on_flop'):
            if (AMHOT.overcards_in_num_list_do_not_complete_straight_turn1 >= 3 and AMHOT.turn1_nums[0] in AMHOT.num_list and
                AMHOT.turned_two_pair_with_top_pair_turn2 and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.A2345_straight_completed_on_turn1 and not AMHOF.is_straight_completed_on_flop1) or \
               (AMHOT.overcards_in_num_list_do_not_complete_straight_turn2 >= 3 and AMHOT.turn2_nums[0] in AMHOT.num_list and
                 AMHOT.turned_two_pair_with_top_pair_turn1 and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.A2345_straight_completed_on_turn2 and not AMHOF.is_straight_completed_on_flop2):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if my_SPR_before_any_betting <= 3 or higest_SPR_of_other_players_in_pot <= 3:
                            return 'BET', False
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # VERY SIMILAR situation to above
        # snips2_scenario4; I was aggressor on flop, and IP, and checked to me on turn
        # I have set on A2345 straight that completed on turn, and other board I turned weakest (any) straight, I have flush draw too in this case.
        # SPR between opp and myself is around 3
        # TODO: check straights not completed with same nums**
        # TODO: check non-obv straight completed on turn where I do NOT have set.
        if no_players_in_pot == 2 and in_position and extra_information.get('i_bet_on_flop'):
            if (AMHOT.turned_some_set_turn1 and (AMHOT.A2345_straight_completed_on_turn1 or AMHOT.nothing_completed_turn1) and
                AMHOT.turned_some_straight_turn2 and not AMHOF.is_straight_completed_on_flop2 and AMHOT.not_obvious_straight_completed_on_turn2) or \
               (AMHOT.turned_some_set_turn2 and (AMHOT.A2345_straight_completed_on_turn2 or AMHOT.nothing_completed_turn2) and
                 AMHOT.turned_some_straight_turn1 and not AMHOF.is_straight_completed_on_flop1 and AMHOT.not_obvious_straight_completed_on_turn1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if my_SPR_before_any_betting <= 3 or higest_SPR_of_other_players_in_pot <= 3:
                            return 'BET', False

        # old_bot_run7 scenario9;
        # Very specific situation where multi-way and small bet and I am drawing to nuts
        # top twp pair on straight completed board and second nut wrap (or can code open-ended straight draw to nut straight)
        if (AMHOT.turned_top_two_pair_turn1 and AMHOT.turned_nut_straight_draw_turn2) or \
              (AMHOT.turned_top_two_pair_turn2 and AMHOT.turned_nut_straight_draw_turn1):
            if [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                if my_SPR_before_any_betting >= 9 and guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # SPR very shallow with enough of equity on one turn at least
        # old_bot_run5_scenario14; I have top set on flop with some flush draw, and on turn some straight completed
        # SPR between myself and opp is <= 1.5; I should BET and GET IT IN. SPR too shallow to do anything else
        # Hmm if more than one player pot could be bigger? - i.e. should restrict this to heads up? Or short handed?
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOT.did_straight_complete_on_turn1) or \
              (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOT.did_straight_complete_on_turn2):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                if no_players_in_pot <= 3:
                    return 'BET', False

        # Similar to above but stronger imo
        # old_bot_run6_2_scenario3 Top set nut flush draw noth complete and other turn non-obv straight completed on other turn 10 6 4 and 8 on turn
        # Opp's SPR is just under 2, should 100% get it in; on flop I had two inside straight draws and an overpair
        # N.B. I don't hate a call given SPR is 2, but am I folding anything on river? YES, if other flush draw completes?
        # TODO: quite complicated/specific scenario, is it right to say top set nut flush draw noth completed one turn;
        #   other turn nothing was completed on flop, on turn no board pair and no flush completed?
        #   if it's been bet but not three bet, call?
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.nothing_completed_turn1 and AMHOF.nothing_completed_flop2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.nothing_completed_turn2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # old_bot_run5_scenario3;
        # short-handed (but can be more players) I have top set on straight completed turn. My SPR is >= 3
        # Other turn I have overpair and inside straight draw
        if (AMHOT.turned_top_set_turn1 and AMHOT.did_straight_complete_on_turn1 and (turned_something_weak_turn2 or hit_anything_rated_turn2)) or \
            (AMHOT.turned_top_set_turn2 and AMHOT.did_straight_complete_on_turn2 and (turned_something_weak_turn1 or hit_anything_rated_turn1)):
            if my_SPR_before_any_betting >= 3 and [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # VERY SIMILAR TO ABOVE; but it is heads up (above checks for more than one person in pot)
        # here I also have nut flush draw to go along with my top set on straight completed board
        if (AMHOT.turned_top_set_turn1 and AMHOT.did_straight_complete_on_turn1 and AMHOT.turned_second_nut_flush_draw_overpair_noth_complete_turn2) or \
            (AMHOT.turned_top_set_turn2 and AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_second_nut_flush_draw_overpair_noth_complete_turn1):
            if no_players_in_pot == 2 and guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # new_bot_run30;
        # full-ring, checked on flop on turn someone bet and I am IP to them
        # I have set on one turn (any set, second lowest in this case), nothing completed
        # on other turn straight completed with double flush draw and I have a nut flush draw (or can code double flush draw)
        # CALL
        if extra_information.get('checked_on_flop'):
            if (AMHOT.turned_some_set_turn1 and AMHOT.nothing_completed_turn1 and AMHOT.did_straight_complete_on_turn2 and
                    (AMHOT.turned_double_flush_draw_turn2 or AMHOT.turned_nut_flush_draw_turn2)) or \
                (AMHOT.turned_some_set_turn2 and AMHOT.nothing_completed_turn2 and AMHOT.did_straight_complete_on_turn1 and
                    (AMHOT.turned_double_flush_draw_turn1 or AMHOT.turned_nut_flush_draw_turn1)):
                if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                    return 'CALL', False

        # new_bot_run30_scenario7; checked on flop both straights completed and closed
        # nothing changed on turn, and on one turn I have top set or middle set with top set blocker
        # We are 4 ways; code this. And it is checked to me -> BET (even if not IP)
        # plan is to call on the river if
        # Crucially board where I have set only one combi of straight completion possible (Q J in this case)
        if extra_information.get('checked_on_flop'):
            if ((AMHOT.open_or_closed_straight_turn1 == 'C' and AMHOT.open_or_closed_straight_turn2 == 'C' and
                len(AMHOT.two_card_combi_completing_straight_on_turn1) == 1 and
                    (AMHOT.turned_top_set_turn1 or AMHOF.flopped_middle_set_with_top_set_blockers_flop1)) or
                (AMHOT.open_or_closed_straight_turn2 == 'C' and AMHOT.open_or_closed_straight_turn1 == 'C' and
                 len(AMHOT.two_card_combi_completing_straight_on_turn2) == 1 and
                    (AMHOT.turned_top_set_turn2 or AMHOF.flopped_middle_set_with_top_set_blockers_flop2))):
                if not guy_to_right_bet_size:
                    return 'BET', False

        if guy_to_right_bet_size:
            return 'FOLD', False
        return 'CALL', False


    def stack_strat_on_turn(self, AMHOF, AMHOT, guy_to_right_bet_size, has_it_been_three_bet, extra_information,
                            SPR_of_table_not_including_me, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                            higest_SPR_of_other_players_in_pot, no_players_in_pot, chips_detection, my_position, in_position):
        """See test_suite/test_stack_strat_on_turn for all scenarios.
            N.B. The majority of scenarios below I have strong equity but NOT have the nuts! - very strong draw only, so better
            to be aggro and continue in position only."""

        # dr18_scenario1 top set on flop but second set on turn; one toned
        # other turn I have open-ended straight draw with higher than 10 flush draw.
        # I BET on flop, and I am OOP heads up on turn, SPR is 6 btw myself and opp; should BET or check raise.
        # I prefer BET for some reason, but can change later on
        # I'm writing it so that I can add more hands here later in similar situation where top set on flop but second set on turn
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOT.nothing_completed_turn1:
            if AMHOT.turned_nut_straight_draw_turn2 and AMHOT.turned_flush_draw_above_ten_turn2:
                return False, 'BET', True

        # HELL YES; the below was added for dr18 above.
        # new_bot_run13_scenario3; I think need to be careful with this because someone legit could turn a higher set; so need to confine this to 'lower' SPR
        # Say 3?
        # TODO check the dr18 scenario SPR is also <= 3
        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOT.nothing_completed_turn2:
            if AMHOT.turned_nut_straight_draw_turn1 and AMHOT.turned_flush_draw_above_ten_turn1:
                if my_SPR_before_any_betting <= 3 or higest_SPR_of_other_players_in_pot <= 3:
                    return False, 'BET', True

        # bot_run25_scenario2_on_turn top_set_turn1 nothing complete with flush and straight draw other turn
        # N.B. if I have middle set with top card blocker, I code it as top set!
        if (AMHOT.turned_top_set_nothing_completed_turn1 and AMHOT.turned_some_flush_draw_on_turn2 and AMHOT.turned_any_straight_draw_turn2) or \
                (AMHOT.turned_top_set_nothing_completed_turn2 and AMHOT.turned_some_flush_draw_on_turn1 and AMHOT.turned_any_straight_draw_turn1):
            return True, 'BET', True

        # The next few scenarios are from 'test4'
        # both turns I have some set and nut flush draw on str8 comp turn; more than 50%, especially if straight completed can assume opp has straight
        if AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2:
            return True, 'BET', False
        # Very similar to above scenario
        # one turn I have some set nut flush draw on straight completed turn,
        # other turn I have top set some flush draw on straight completed turn
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_top_set_some_flush_draw_straight_completed_turn2) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_top_set_some_flush_draw_straight_completed_turn1):
            return True, 'BET', True

        # some set and nut flush draw on straight completed turn,
        # and other I have straight and flush draw, none is nutted necessarily
        # Bot_run41_scenario1; same nut flush draw both turns, set as well on one,and inside straight draw on the other turn.
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and (
                AMHOT.turned_some_straight_and_flush_draw_turn2 or AMHOT.turned_nut_flush_draw_turn2)) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and (
                        AMHOT.turned_some_straight_and_flush_draw_turn1 or AMHOT.turned_nut_flush_draw_turn1)):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # some set and nut flush draw on straight completed turn,
        # other turn I have set on straight completed board
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return True, 'CALL', False

        # Capturing few scenarios where I was aggressor on flop or no aggressor and SPR is low-ish
        # TODO: N.B. SPR was 2.5 in below logic I changed to 4, later come back again but with recent play 4 is right in terms of someone bet and I am going all in
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            if higest_SPR_of_other_players_in_pot <= 4 or my_SPR_before_any_betting <= 4:

                # 1. some set on both turns and SPR < 2.5, other scenarios played correctly in main function, so just adding this one
                # if I was aggro on flop or no aggro on flop, and with low SPR defo get it in
                if AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_nothing_completed_turn2:
                   return True, 'BET', True
        
                # 2. some set one turn, some set AND nut flush on completed straight board other turn
                # N.B. I'll differentiate; if I have nut flush draw and set on straight completed board-> BET get it in
                # if just flush draw, even with two pair then play more passive, as I have less equity
                if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_with_something_completed_turn2 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                    (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_some_set_with_something_completed_turn1 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.did_straight_complete_on_turn1):
                    return True, 'BET', True
                # 2.5 same as above but only nut flush draw on other board
                # Two pair + nut flush draw = 13 outs, set + nut flush draw = 19 outs ; quite a bit of difference
                if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_nut_flush_draw_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                     (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_nut_flush_draw_turn1 and AMHOT.did_straight_complete_on_turn1):
                    # Given the SPR, I think it's fine to BET even OOP; but if it's higher than I prefer only IP
                    if guy_to_right_bet_size:
                        return True, 'CALL', True
                    else:
                        return True, 'BET', True

                # 3
                # test4 some set and nut flush draw on straight completed turn,
                # two pair with top pair and straight draw other turn
                # If OOP, better to take free card; unless I was bettor on flop? Yes, you want to deny equity.
                if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_two_pair_with_top_pair_turn2 and AMHOT.turned_any_straight_draw_turn2) or \
                    (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_two_pair_with_top_pair_turn1 and AMHOT.turned_any_straight_draw_turn1):
                    return True, 'BET', True

                # 4
                # some set and nut flush draw on straight completed turn,
                # other turn I have set on straight completed board
                if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                        (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1):
                    return True, 'BET', True

        # test4 some set and nut flush draw on straight completed turn,
        # two pair with top pair and straight draw other turn
        # If OOP, better to take free card; unless I was bettor on flop? Yes, you want to deny equity.
        # Added above if SPR is lowish then BET otherwise only bet in position
        if (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn1 and AMHOT.turned_two_pair_with_top_pair_turn2 and AMHOT.turned_any_straight_draw_turn2) or \
                (AMHOT.turned_nut_flush_draw_some_set_with_straight_compl_turn2 and AMHOT.turned_two_pair_with_top_pair_turn1 and AMHOT.turned_any_straight_draw_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # test5 top set some flush on straight completed turn
        # other turn I have some straight draw and some flush draw
        # old_bot_run7_scenario6_2; TODO: consider adding something more specific? As I have nut flush draw inside straight draw and other more specific stuff
        if (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
                (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                # dr4 scenario1 if SPR is low should 100% get it in as well
                elif my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
                    else:
                        # Continue only if more than one player in pot, TODO: perhaps SPR is higher and I am last to act? And I have nutted draw?
                        if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                            return True, 'CALL', False

        # test5 top set some flush on straight completed turn
        # other turn I have two pair with top pair and straight draw
        # Too much equity to do anything else
        if (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_two_pair_with_top_pair_and_straight_draw_turn2) or \
            (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_two_pair_with_top_pair_and_straight_draw_turn1):
            if extra_information.get('opp_bet_on_flop'):
                # The exception to getting it in, since opp may have top set on non-completed turn
                if guy_to_right_bet_size:
                    return True, 'CALL', False
            return True, 'BET', False

        # test5 top set some flush on straight completed turn
        # other turn I have set on completed straight
        if (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn1 and AMHOT.turned_some_set_with_something_completed_turn2) or \
            (AMHOT.turned_top_set_some_flush_draw_straight_completed_turn2 and AMHOT.turned_some_set_with_something_completed_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
                    else:
                        # Continue only if more than one player in pot
                        if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                            return True, 'CALL', False

        # Bot_run41_scenario1; same nut flush draw both turns, set as well on one but straight completed on it;
        # other turn nothing completed.
        # IMPORTANTLY the guy who did the real bet has SPR >=3/3.5, and so do I - i.e. I need implied odds to make this call!
        if AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2:
            if (AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1) or (AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                        return True, 'CALL', False


        # VERY SIMILAR TO ABOVE SCENARIO
        # bot_run21_2_scenario1 nut flush draw both turns, and nut wrap one turn, other
        # turn I have top two pair above ten.
        # GET THE MONEY IN.
        if AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2:
            if (AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_top_two_pair_above_ten_turn2) or (
                    AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turned_top_two_pair_above_ten_turn1):
                return True, 'BET', False

        # bot_run42_scenario1 I had nut straight on flop, because second nut straight on turn, opp checked to
        # me and their SPR was 1.2; other board not completed -> BET and get it in.
        # bot_run42_scenario5
        if (AMHOT.turned_second_nut_straight_turn1 and AMHOF.flopped_nut_straight_flop1) or \
            (AMHOT.turned_second_nut_straight_turn2 and AMHOF.flopped_nut_straight_flop2):
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    if extra_information.get('i_bet_on_flop') and not guy_to_right_bet_size:
                        return True, 'BET', False

        # SEMI-BLUFF
        # some set one turn, also set on other turn but straight completed
        if (AMHOT.turned_some_set_nothing_completed_turn1 and AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2) or \
                (AMHOT.turned_some_set_nothing_completed_turn2 and AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
        
        return False, 'filler', False

    def short_stack_all_in_bet_analysis(self, AMHOF, AMHOT, guy_to_right_bet_size, has_it_been_three_bet,
                                        extra_information, SPR_of_table_not_including_me, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                                        higest_SPR_of_other_players_in_pot,no_players_in_pot, chips_detection, my_position, in_position,
                                        hit_anything_rated_turn1, hit_anything_rated_turn2):
        """We are in this function if biggest_bet is < 0.5 pot_size on turn and is all in and my_SPR_before_any_betting > 1.5 pot_size"""
        # old_bot_run6_2 scenario2
        if hit_anything_rated_turn1 or hit_anything_rated_turn2:
            if guy_to_right_bet_size and not has_it_been_three_bet:  # this should be true by the definition of being in this function but just in case
                if no_players_to_act_ahead_of_me == 0:
                    return True, 'CALL', False

        return False, 'filler', 'filler'

    def check_to_faint_weakness_with_nuts(self, AMHOF, AMHOT, in_position, guy_to_right_bet_size, no_players_in_pot,
                                          am_i_in_position_to_bettor, my_position, extra_information):
        """
        new_bot_run30_turn_scenario1 inspired this following logic:
        - IF I HAVE A BIG DRAW on other turn or something rated, then check and faint weakness.
        But if I have NOTHING, then BET, because I WANT FOLDS!!!
        """

        # A made up scenario based on new_bot_run30_turn_scenario1; where on other flop I have flush draw and straight draw,
        # then should go for check raise - but special one where it guarantees it regardless of other things like SPR
        # I can do this by checking if everyone checks and raising if someone bet :) ... clever
        if (AMHOT.turned_overhouse_turn1 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
            (AMHOT.turned_overhouse_turn2 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
            if extra_information.get('opp_bet_on_flop') and extra_information.get('pos_of_bettor_on_flop') > my_position:
                # notice the MANUAL CHECK RAISE - clever.
                if not guy_to_right_bet_size:
                    return 'CALL', False
                else:
                    return 'BET', False
        return 'BET', True


    def analyse_action_on_turn(self, hand_ratings_turn1_summary, hand_ratings_turn2_summary, extra_information,
                               AMHOF, AMHOT, my_SPR_before_any_betting, no_players_to_act_ahead_of_me,
                               guy_to_right_bet_size, has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                               SPR_of_table_not_including_me, pos_of_bettor_on_flop, my_position, chips_detection,
                               short_stack_all_in_bet):
        """
        """
        anything_rated_on_turn1 = True if any([hand for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)]) else False
        anything_rated_on_turn2 = True if any([hand for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)]) else False

        lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers = None, None
        pos_of_bettors_and_callers = [opp for opp in chips_detection if chips_detection[opp]]
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
        lowest_SPR_of_other_players_in_pot = min([val for val in SPR_of_table_not_including_me.values() if val != 0])
        if guy_to_right_bet_size:
            lowest_spr_of_bettors_and_callers = min(SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp != my_position)
            highest_spr_of_bettors_and_callers = max(SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp != my_position)

        in_position = True if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0) else False

        # inspiration new_bot_run12_scenario1
        in_position = (True if extra_information.get('checked_on_flop') and not guy_to_right_bet_size and
                               no_players_in_pot == 6 and no_players_to_act_ahead_of_me <= 2 else in_position)

        # V IMP - general exploit from turn to river.
        # If straight is made on turn or nut house on turn and someone bets and I am IP to them.
        # If nothing changes on the river where I have (shared) nuts on the turn, and they check to me -> BET
        # Idea is that they may be playing the other board and it changed nuts; or even on turn flush completed and I called as I have nut straight
        if (AMHOT.turned_nut_straight_turn1 and AMHOF.flopped_nut_straight_flop1) or (
                AMHOT.turned_nut_straight_turn2 and AMHOF.flopped_nut_straight_flop2) or \
                (AMHOT.turned_nut_house_turn1 and AMHOF.flopped_nut_house_on_flop1) or (
                AMHOT.turned_nut_house_turn2 and AMHOF.flopped_nut_house_on_flop2):
            if extra_information.get('opp_bet_on_flop') and extra_information.get('pos_of_bettor_on_flop') < my_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run63_scenario4, nut straight one turn and flush completed on other, if my_SPR <= 1 or opp's SPR <= 1
        # bot_run70 scenario2
        # Can you think of any scenario where you wouldn't get the below in, not off the top of my head.
        if hand_ratings_turn1_summary.get('shared_nuts') or hand_ratings_turn2_summary.get('shared_nuts'):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', True

        # EXPLOIT/Semi-bluff: if heads up, I was aggressor on flop, one of the board pairs
        # checked to me on turn, SPR of both me and opp >=3 -> BET
        # TODO: should I only do this if I have something on other turn? YES, I added this below; anything rated (N.B. anything rated covers a lot if we include weaker_draw, which is what I want in this case)
        # dr17_scenario1 / old_bot_run7_scenario7 ;
        # Making it more logical / tighter where other flop DID NOT CHANGE and is 'closed' to some degree;
        # OR rather I have decent equity like straight and flush draw on other turn
        # ADDED later: new_bot_run29_scenario2; I wasn't in the scenario but pretending I am one of the players
        if no_players_in_pot == 2:
            if no_players_to_act_ahead_of_me == 0:
                if extra_information.get('i_bet_on_flop') and not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                        if (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1 and (
                                AMHOF.is_straight_completed_on_flop2 or AMHOT.did_straight_complete_on_turn2) or anything_rated_on_turn2) or \
                            (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2 and (
                                AMHOF.is_straight_completed_on_flop1 or AMHOT.did_straight_complete_on_turn1) or anything_rated_on_turn1):
                            return 'BET', False

            # Multi-way Only EXPLOIT if in position, otherwise better to take free card.
            else:
                if in_position:
                    if my_SPR_before_any_betting >= 3 and lowest_SPR_of_other_players_in_pot >= 3:
                        if (AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1 and any(hand_ratings_turn2_summary.get(hand) for hand in [
                            'stronger_draw', 'current_nuts', 'shared_nuts', 'strong_backup_hand', 'made_hand_but_pot_dominated'])) or \
                            (AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2 and any(hand_ratings_turn1_summary.get(hand) for hand in [
                            'stronger_draw', 'current_nuts', 'shared_nuts', 'strong_backup_hand', 'made_hand_but_pot_dominated'])):
                            return 'BET', False

        turned_something_weak_turn1 = any([AMHOT.turned_top_two_pair_turn1, AMHOT.turned_some_flush_draw_on_turn1,
                                            AMHOT.turned_some_set_turn1, AMHOT.turned_any_straight_draw_turn1,
                                            AMHOT.turned_some_wrap_draw_turn1, AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn1,
                                           (AMHOT.turned_inside_straight_draw_turn1 and AMHOT.turned_overpair_to_any_turn1)
                                            ])
        turned_something_weak_turn2 = any([AMHOT.turned_top_two_pair_turn2, AMHOT.turned_some_flush_draw_on_turn2,
                                            AMHOT.turned_some_set_turn2, AMHOT.turned_any_straight_draw_turn2,
                                            AMHOT.turned_some_wrap_draw_turn2, AMHOT.turned_non_nut_straight_draw_on_straight_completed_turn2,
                                           (AMHOT.turned_inside_straight_draw_turn2 and AMHOT.turned_overpair_to_any_turn2)
                                            ])

        # SEMI-BLUFFING!!! Flush completed which I don't have but have something on the other turn
        # new_bot_run12_scenario3 and 4; short-handed checked on flop and turn
        # we have mediocre hand on one turn (two pair with top pair to be specific)
        # flush completed on turn or board paired on turn which we don't have -> BET
        if (not anything_rated_on_turn1 and ((AMHOT.did_board_pair_on_turn1 and not AMHOF.is_board_paired_on_flop1) or (
                AMHOT.did_flush_completed_on_turn1 and not AMHOF.is_flush_completed_on_flop1))) or \
            (not anything_rated_on_turn2 and ((AMHOT.did_board_pair_on_turn2 and not AMHOF.is_board_paired_on_flop2) or (
                AMHOT.did_flush_completed_on_turn2 and not AMHOF.is_flush_completed_on_flop2))):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                    if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                        if not guy_to_right_bet_size:
                            if not anything_rated_on_turn1:
                                if any([hand_ratings_turn2_summary.get('strong_backup_hand'),
                                        hand_ratings_turn2_summary.get('stronger_draw'),
                                        hand_ratings_turn2_summary.get('shared_nuts')]) or AMHOT.turned_two_pair_with_top_pair_turn2:
                                    return 'BET', False
                            if not anything_rated_on_turn2:
                                if any([hand_ratings_turn1_summary.get('strong_backup_hand'),
                                        hand_ratings_turn1_summary.get('stronger_draw'),
                                        hand_ratings_turn1_summary.get('shared_nuts')]) or AMHOT.turned_two_pair_with_top_pair_turn1:
                                    return 'BET', False


        # new_bot_run22_scenario4; it was running through the absolute_nuts below where it would just bet.
        # But I want it to call in this situation
        # I have nut flush on the turn, and other board is paired (doesn't really matter how paired)
        # if it is heads up, and I am facing a BET then always call, can't think of a scenario where I would raise;
        # UNLESS two players interested in pot before me, then worth raising.
        if (AMHOT.turned_nut_flush_turn1 and AMHOT.did_board_pair_on_turn2) or (AMHOT.turned_nut_flush_turn2 and AMHOT.did_board_pair_on_turn1):
            if guy_to_right_bet_size:
                if sum(chips_detection[pos] for pos in chips_detection if pos != my_position) >= 2:
                    # One player has bet and another has called or raised, so I am happy to get it in
                    return 'BET', False
                return 'CALL', False
            else:
                # if no one bet, then I would want to bet if no one ahead of me and checked to me
                if no_players_to_act_ahead_of_me == 0:
                    return 'BET', False
                else:
                    if extra_information.get('checked_on_flop') and (AMHOF.is_board_paired_on_flop1 or AMHOF.is_board_paired_on_flop2):
                        # if board was paired on the flop and no one bet unlikely someone will be ont he turn, so let's bet if it is checked to me.
                        return 'BET', False
                    # TODO: could dig a bit deeper and checked if anyone bet on the flop and if flop was paired on the flop
                    #  to see if I should bet or check
                    return 'CALL', False

        if hand_ratings_turn1_summary.get('absolute_nuts') or hand_ratings_turn2_summary.get('absolute_nuts'):
            # TODO: come back here when other scenarios are hit that run through here :)
            # TODO: on paired board if I have nut flush on other board it is running through here****
            # N.B. if there are people behind, worth calling to get more peeps in the pot?
            # Weighing that up with getting it in with someone who is on a draw and misses and you stack them... hmmmm
            # Or if you don't have anything on other board.
            return self.check_to_faint_weakness_with_nuts(AMHOF, AMHOT, in_position, guy_to_right_bet_size, no_players_in_pot,
                                                          am_i_in_position_to_bettor, my_position, extra_information)
        
        # I have nut straight on both turns
        if hand_ratings_turn1_summary.get('shared_nuts') and hand_ratings_turn2_summary.get('shared_nuts'):
            return 'BET', True

        # helper, if I hit anything in hand_ratings_board1 or hand_ratings_board2
        hit_anything_rated_turn1 = True if any([hand for hand in (hand_ratings_turn1_summary[level] for level in hand_ratings_turn1_summary)]) else False
        hit_anything_rated_turn2 = True if any([hand for hand in (hand_ratings_turn2_summary[level] for level in hand_ratings_turn2_summary)]) else False

        # stack strat on turn - where plan if for stacks to go in.
        stack_strat_cond_met, action_on_turn, check_raise = self.stack_strat_on_turn(AMHOF, AMHOT, guy_to_right_bet_size,
                                                                                     has_it_been_three_bet,
                                                                                     extra_information, SPR_of_table_not_including_me,
                                                                                     my_SPR_before_any_betting,
                                                                                     no_players_to_act_ahead_of_me,
                                                                                     higest_SPR_of_other_players_in_pot,
                                                                                     no_players_in_pot, chips_detection, my_position, in_position)
        if stack_strat_cond_met:
            return action_on_turn, check_raise

        # Where opp bets < 0.5 pot on turn and is all in and my_SPR_before_any_betting > 1.5 * pot_size
        if short_stack_all_in_bet:
            short_stack_all_in_bet_cond_met, action_on_turn, check_raise = self.short_stack_all_in_bet_analysis(AMHOF, AMHOT, guy_to_right_bet_size,
                                                                                                                has_it_been_three_bet, extra_information,
                                                                                                                SPR_of_table_not_including_me,
                                                                                                                my_SPR_before_any_betting,
                                                                                                                no_players_to_act_ahead_of_me,
                                                                                                                higest_SPR_of_other_players_in_pot,
                                                                                                                no_players_in_pot,
                                                                                                                chips_detection, my_position,
                                                                                                                in_position, hit_anything_rated_turn1, hit_anything_rated_turn2)
            if short_stack_all_in_bet_cond_met:
                return action_on_turn, check_raise



        # if board pairs, very binary so treat it separately;
        if AMHOT.did_board_pair_on_turn1 or AMHOT.did_board_pair_on_turn2:
            return self.board_paired_on_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                             hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT, my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet,
                                             turned_something_weak_turn1, turned_something_weak_turn2, am_i_in_position_to_bettor, higest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                                             highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers, SPR_of_table_not_including_me, in_position, chips_detection, my_position)
        # if flush completes, very binary so treat it separately;
        if AMHOT.did_flush_completed_on_turn1 or AMHOT.did_flush_completed_on_turn2:
            return self.flush_completed_on_turn_play(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size,
                                                     hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                     hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                                     my_SPR_before_any_betting, no_players_in_pot, has_it_been_three_bet, SPR_of_table_not_including_me,
                                                     higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor, lowest_SPR_of_other_players_in_pot,
                                                     lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers, in_position)
        # Treat Straight completed on turn separately
        if AMHOT.turned_nut_straight_turn1 or AMHOT.turned_nut_straight_turn2:
            return self.turned_nut_straight_on_a_turn(no_players_to_act_ahead_of_me, extra_information,
                                                      guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                      hand_ratings_turn2_summary, hit_anything_rated_turn1,
                                                      hit_anything_rated_turn2, AMHOF, AMHOT,
                                                      my_SPR_before_any_betting, no_players_in_pot,
                                                      has_it_been_three_bet, am_i_in_position_to_bettor,
                                                      higest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                                                      pos_of_bettor_on_flop, my_position, in_position)

        # Treat straight completing on turn separately (I may not have NUT straight, if I did it would go into function above)
        if AMHOT.did_straight_complete_on_turn1 or AMHOT.did_straight_complete_on_turn2:
            return self.straight_completed_on_turn(no_players_to_act_ahead_of_me, extra_information,
                                                    guy_to_right_bet_size, hand_ratings_turn1_summary,
                                                    hand_ratings_turn2_summary,
                                                    hit_anything_rated_turn1,
                                                    hit_anything_rated_turn2, AMHOF, AMHOT,
                                                    my_SPR_before_any_betting, no_players_in_pot,
                                                    has_it_been_three_bet, am_i_in_position_to_bettor,
                                                    higest_SPR_of_other_players_in_pot,
                                                    lowest_SPR_of_other_players_in_pot, chips_detection,
                                                    my_position, in_position, turned_something_weak_turn1,turned_something_weak_turn2,
                                                    lowest_spr_of_bettors_and_callers=lowest_spr_of_bettors_and_callers,
                                                    highest_spr_of_bettors_and_callers=highest_spr_of_bettors_and_callers)

        # Treat top set nothing complete separately
        if AMHOT.turned_top_set_nothing_completed_turn1 or AMHOT.turned_top_set_nothing_completed_turn2:
            return self.turned_top_set_nothing_completed_on_a_turn(no_players_to_act_ahead_of_me, extra_information, guy_to_right_bet_size, hand_ratings_turn1_summary, hand_ratings_turn2_summary,
                                                                   hit_anything_rated_turn1, hit_anything_rated_turn2, AMHOF, AMHOT,
                                                                   my_SPR_before_any_betting, no_players_in_pot, SPR_of_table_not_including_me,
                                                                   higest_SPR_of_other_players_in_pot, am_i_in_position_to_bettor,  chips_detection, my_position,
                                                                   has_it_been_three_bet, in_position)


        # Bot_run25_scenario3_turn_nut_wrap_both_flops_on_any_board_SPR_before_bet_greater_than4_last_to_act_call
        # You have 26% on both flops which is 52% total
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2:
            if guy_to_right_bet_size and not has_it_been_three_bet:  # even if OOP sill call with SPR?
                if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                    return 'CALL', False
        
        # Special cases
        # bot_run28_scenario3 inside straight draw nut flush draw turn1, wrap on rainbow turn2 ob
        # You have 50% + total to hit
        if (AMHOT.turned_nut_flush_draw_inside_straight_draw_turn1 and AMHOT.turned_some_wrap_draw_turn2 and AMHOT.turn2_rainbow) or \
            (AMHOT.turned_nut_flush_draw_inside_straight_draw_turn2 and AMHOT.turned_some_wrap_draw_turn1 and AMHOT.turn1_rainbow):
            if guy_to_right_bet_size and not has_it_been_three_bet:  # only call in position? I took that away because equity is 50% +
                if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                    return 'CALL', False
            elif not guy_to_right_bet_size:
                if in_position:
                    return 'BET', False  # could take free card

        # bot_run47_scenario2 nut flush draw both turns; it is 36% total to hit on either boards
        # Need to have more than one player to make the call worth it!
        if AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_flush_draw_turn2:
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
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
                # I am IP
                if in_position:
                    # Unless SPR is low, play tight and fold all else, my hand is not strong if opp bet on flop and on turn
                    if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                        return 'BET', False
                    # SEMI-BLUFFING HEADS UP
                    # If opp bets on flop but checks on turn though, and it is heads up ;)
                    # then worth betting if SPR permits
                    # TODO: hmmm not sure, better to do this if turn completes something - I think so.
                    # TODO: add this play to turn completing heads up!!! VERY IMPORTANT
                    if no_players_in_pot == 2 and my_position > extra_information.get('pos_of_bettor_on_flop'):
                        if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                            return 'BET', False  # fold if he check raises.

                # I am OOP
                else:
                    # take free card for sure if OOP, only call under very strict conditions; there are much better spots.
                    # I'm actually leaning towards fold here
                    if not has_it_been_three_bet and no_players_to_act_ahead_of_me == 0: # I am closing the action
                        if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                            if my_SPR_before_any_betting >= 6 and lowest_spr_of_bettors_and_callers >= 6:
                                return 'CALL', False

        # I WAS AGGRESSOR ON FLOP OR NO AGGRESSOR
        if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
            # strong but not nutted made hand + strong draw
            if (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('stronger_draw')) or \
                    (hand_ratings_turn2_summary.get('strong_backup_hand') and hand_ratings_turn1_summary.get('stronger_draw')) or \
                    (hand_ratings_turn1_summary.get('strong_backup_hand') and hand_ratings_turn2_summary.get('strong_backup_hand')):
                # I am IP
                if in_position:
                    if not guy_to_right_bet_size:
                        if extra_information.get('checked_on_flop'):
                            return 'BET', False  # Case for taking free card
                    else:
                        if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                            return 'BET', False
                        # FOLD to 3-bet, there are better spots.
                        # Don't think it's worth calling? - making it strict because your hand is not very strong
                        if not has_it_been_three_bet and extra_information.get('checked_on_flop'):
                            if my_SPR_before_any_betting >= 5 and lowest_spr_of_bettors_and_callers >= 5 and am_i_in_position_to_bettor:
                                return 'CALL', False
                # I am OOP
                else:
                    # take free card for sure if OOP
                    if not has_it_been_three_bet and no_players_to_act_ahead_of_me == 0:  # I am closing the action
                        if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                            if my_SPR_before_any_betting >= 4 and lowest_spr_of_bettors_and_callers >= 4:
                                return 'CALL', False

            # stronger draw both hands
            if hand_ratings_turn1_summary.get('stronger_draw') and hand_ratings_turn2_summary.get('stronger_draw'):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # Even if 3-bet I would call 2 monster draws; equity is 50%+ in total
                        # Could change this later with one card to come, restrict this to certain SPR's
                        return 'CALL', False


            # bot_run47_scenario6 I was aggressor on flop, some straight on nut flush draw flop, nothing changed on turn
            # on other flop straight completed on turn I have top set.
            if (AMHOF.flopped_some_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOT.turned_some_straight_turn1 and AMHOF.flopped_what_set_flop2 == 'top' and not AMHOT.did_straight_complete_on_turn2) or \
                    (AMHOF.flopped_some_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOT.turned_some_straight_turn2 and AMHOF.flopped_what_set_flop1 == 'top' and not AMHOT.did_flush_completed_on_turn1):
                if extra_information.get('i_bet_on_flop') or extra_information.get('checked_on_flop'):
                    if higest_SPR_of_other_players_in_pot <= 1.2 or my_SPR_before_any_betting <= 1.2:
                        return 'BET', False
                # Unless it is short handed, prefer taking free card
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                # TODO: add consideration if guy bets? Fold, unless specific scenario? - my hand is not bad actually; my straight is likely good
                # I think I should continue if it is heads up, and SPR was decent.

        # bot_run97 scenario1 I was aggressor on flop, I have nut wrap both flops
        # nothing completed on turn I still have nut wrap both turns, but also turned a set
        # Opp bets into me, I should call if I am IP or OOP if SPR >= 2
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and (AMHOT.turned_some_set_turn1 or AMHOT.turned_some_set_turn2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                # TODO: add if I am closing the action? or I don't mind since if someone raises i have equity I believe to call off multi-way
                return 'CALL', False
        # similar to above if SPR is high, and at least one turn is rainbow and I have nut wrap on both turns
        # And crucially I am in position -> CALL
        if AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn2 and (AMHOT.turn1_rainbow or AMHOT.turn2_rainbow):
            if my_SPR_before_any_betting >= 3 and (highest_spr_of_bettors_and_callers >= 3 or lowest_spr_of_bettors_and_callers >= 3):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # old_bot_run6_1_scenario8;
        # short-handed or heads up, checked on flop and to me on turn
        # I am last to act. I have bottom set one turn and flush + straight draw on other nothing is completed
        # TODO: I won't code out nothing is completed; I don't think any hard if straight is completed tbf
        #   I think worth checking straight not completed on both? - but it is checked on flop and turn so pot will be small-ish
        if (AMHOT.turned_some_set_turn1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
            (AMHOT.turned_some_set_turn2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
            if extra_information.get('checked_on_flop'):
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run8_scenario3; checked on flop and turn, I am IP
        # I have nut wrap one flop (non-rainbow and I don't have flush draw)
        # Other flop I have open-ended straight draw to the nuts (second nut wrap actually) and flush draw above 10.
        if extra_information.get('checked_on_flop'):
            if in_position:
                if ((AMHOT.turned_nut_straight_draw_turn1 and AMHOT.turned_flush_draw_above_ten_turn1 and
                    AMHOT.turned_nut_wrap_draw_turn2) or
                   (AMHOT.turned_nut_straight_draw_turn2 and AMHOT.turned_flush_draw_above_ten_turn2 and
                     AMHOT.turned_nut_wrap_draw_turn1)):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run23_scenario5;
        # Either multi-way and more than one shown interest in pot or I am IP; SPR >= 8 (so bet is not so big)
        # Nut wrap on any turn, and other turn I have any two pair with inside nut straight draw OR two pair with top pair
        if (AMHOT.turned_nut_wrap_draw_turn1 and ((AMHOT.turned_any_two_pair_in_my_hand_turn2 and AMHOT.turned_inside_straight_draw_turn2) or AMHOT.turned_two_pair_with_top_pair_turn2)) or \
            (AMHOT.turned_nut_wrap_draw_turn2 and ((AMHOT.turned_any_two_pair_in_my_hand_turn1 and AMHOT.turned_inside_straight_draw_turn1) or AMHOT.turned_two_pair_with_top_pair_turn1)):
            if my_SPR_before_any_betting >= 8 and guy_to_right_bet_size and not has_it_been_three_bet:
                if in_position or [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                    return 'CALL', False

        # new_bot_run12_scenario2 I have top two pair on two toned board where top two cards > 4 apart
        if (AMHOT.turned_top_two_pair_first_two_nums_more_than_four_apart_turn1 and (AMHOT.turned_second_nut_flush_draw_turn1 or AMHOT.turn1_rainbow) and
                AMHOT.nothing_completed_turn2 and AMHOT.is_flush_draw_on_turn2 and AMHOT.two_card_straight_draw_combis_on_turn2) or \
            (AMHOT.turned_top_two_pair_first_two_nums_more_than_four_apart_turn2 and (AMHOT.turned_second_nut_flush_draw_turn2 or AMHOT.turn2_rainbow) and
                AMHOT.nothing_completed_turn1 and AMHOT.is_flush_draw_on_turn1 and AMHOT.two_card_straight_draw_combis_on_turn1):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size and extra_information.get('checked_on_flop'):
                    return 'BET', False

        # snips2_scenario2 nut flush draw nut wrap one turn
        # and other turn two pairs/set nothing completed
        if (AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn1 and
                ((AMHOT.turned_top_two_pair_turn2 or AMHOT.turned_two_pair_with_top_pair_turn2 or AMHOT.turned_some_set_turn2) and
                 AMHOT.nothing_completed_turn2)) or \
            (AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_nut_wrap_draw_turn2 and
                ((AMHOT.turned_top_two_pair_turn1 or AMHOT.turned_two_pair_with_top_pair_turn1 or AMHOT.turned_some_set_turn1) and
                 AMHOT.nothing_completed_turn1)):
            if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                return 'BET', False
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
        # Same as above but straight+flush draw instead of set/two pair, prefer to check/call this and take free card, as it is purely drawing
        if (AMHOT.turned_nut_flush_draw_turn1 and AMHOT.turned_nut_wrap_draw_turn1 and AMHOT.turned_some_straight_and_flush_draw_turn2) or \
            (AMHOT.turned_nut_flush_draw_turn2 and AMHOT.turned_nut_wrap_draw_turn2 and AMHOT.turned_some_straight_and_flush_draw_turn1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # I hit nothing strong enough, check/fold
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False
