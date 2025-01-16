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

    def flopped_any_set_nut_flush_draw_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                            my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                            hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                            my_SPR, my_SPR_before_any_betting, has_it_been_three_bet):
        # top set nut flush draw + something rated ob
        if (AMHOF.flopped_top_set_nut_flush_draw_flop1 and any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary)) or \
            (AMHOF.flopped_top_set_nut_flush_draw_flop2 and any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary)):
            return 'BET', False

        # any set nut flush draw

        # even if I have just top set nut flush draw, if no one bet before me, I should bet.
        # good chance I will hit absolute non-shared nuts on turn
        if AMHOF.flopped_top_set_nut_flush_draw_flop1:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # regardless of other board, I think I would call this if it hasn't been 3-bet
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    # money likely going in, so check if other flop completed.
                    return 'CALL', False

    def flopped_top_set_no_made_straight_or_flush(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                  my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                  hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                  my_SPR, my_SPR_before_any_betting, has_it_been_three_bet):
        # breakpoint()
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
                # bot_run13 - top_set_noth_complete_and_weaker_draw_ob_both_flops_one_toned
                if AMHOF.flop1_one_toned and AMHOF.flop2_one_toned:
                    return 'BET', False
                return 'CALL', False

        # top set + nothing completed on other board (I don't have anything rated on other board)
        # I am in position
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    return 'BET', False
            if not self.guy_to_right_bet_size:
                return 'BET', False
            # After some thought, I am always at least calling in this spot no matter what.
            return 'CALL', False

        # From bot_run8 scenario1_on_flop
        # Small bet relative to my stack, I have top set nothing complete on one flop, and nothing on other.
        # I am IN POSITION. Should call once.
        # Say the bet is 10% or less of my stack, I will call.
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            if no_players_to_act_ahead_of_me <= 1:
                if not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 10:
                        # if my_SPR_before_any_betting >= 10 and it hasn't been three-bet,
                        # then the max player can bet is pot => bet is < 10% of my stack
                        return 'CALL', False

        # From bot_run8 scenario3_top_set_with_second_nut_straight
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_second_nut_straight_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_second_nut_straight_flop1):
            if no_players_to_act_ahead_of_me <= 2:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False


        # TO DO: to add later; if other baord completed and checked to me; if hu then bet, if 3-people and
        # I am last or second last to act and checked to me, BET.
        # After december play, it is almost better if something completes on other board and
        # players have checked foryou to be compared to if nothing was completed.

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def board_paired_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, my_SPR_before_any_betting, extra_information,
                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet, no_players_in_pot):

        # Treat nut house separately
        if AMHOF.nut_house_on_flop1 or AMHOF.nut_house_on_flop2:
            return self.flopped_nut_house(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                          my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                          hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                          AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                          my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                                          has_it_been_three_bet, no_players_in_pot)

        # ADD LATER POTENTIALLY:
        # if SPR is <= 1, and I have any sort of trips or house
        # (with the exception it wasn't three bet pre_flop and there is an ace on
        # the flop that is paired) ; then just get it in regardless. TO DO: NEED TO ADD THE LATTER OF THIS into code.
        # if my_SPR_before_any_betting <= 1:
        #     return 'BET', True

        # I have non-shared nut house on flop.
        if AMHOF.nut_house_not_shared_flop1 or AMHOF.nut_house_not_shared_flop2:
            # later can add more complex stuff if other board is completed etc, but for now bet and get it in.
            return 'BET', True
        
        # bot_run8 scenario2_trips_top_card_paired_fourth_card_on_other_flop
        if AMHOF.trips_tcp_not_shared_flop1 or AMHOF.trips_tcp_not_shared_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False
        # so I guess the below is to consider trips_tcp_not_shared_flop when it has been 3-bet.
        if (AMHOF.trips_tcp_not_shared_flop1 and (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2)) or \
                (AMHOF.nut_house_not_shared_flop2 and (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1)):
            return 'BET', True
        if (AMHOF.trips_tcp_not_shared_flop2 and not AMHOF.nothing_completed_flop2) or \
                (AMHOF.nut_house_not_shared_flop2 and not AMHOF.nothing_completed_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                 return 'CALL', True

        # Similar to directly below where I have trips with 3 or more overs,
        # but I have something very strong on other flop like set or monster_draw. Get it in.
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and
                any([AMHOF.flopped_what_set_flop2 or hand_ratings_flop2_summary.get('monster_draw')])) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and
                any([AMHOF.flopped_what_set_flop1 or hand_ratings_flop1_summary.get('monster_draw')])) :
            return 'BET', True

        # From scenario?? late December 2024; trips top card paired with 3 or more overs + nut flush or nut wrap draws other board -> BET
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # Someone could have nut house so call and proceed with caution
                # Even if three-bet I'd still call I have enough equity without something on other board too.
                return 'CALL', False

        # bot_run7 scenario5 trips on both boards, one top card paired and other non-top card paired
        # To generalise, let's say if trips both boards, then bet if not bet.
        # If bet, call. If three bet, only call if you have top card paired trips with 3 or more overs.
        if AMHOF.flopped_trips_flop1 and AMHOF.flopped_trips_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    if AMHOF.flopped_trips_tcp_three_more_overcards_flop1 or AMHOF.flopped_trips_tcp_three_more_overcards_flop2:
                        return 'CALL', False

        # possible non-nutted houses on flop: 1) underhouse, 2) trips, 3) nut house with overhouse avail
        # N.B. reminder: only 'one' house is possible on the flop, no such thing as second or third nut house.
        if no_players_to_act_ahead_of_me <= 1:
            if not guy_to_right_bet_size:
                if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2) or \
                   (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1):
                    return 'BET', False
            else:
                if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2) or \
                   (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1):
                    if my_SPR >= 4 or my_SPR <= 1:
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        else:
                            return 'CALL', False  # fold to 3-bet

        else:
            if my_SPR >= 9 or my_SPR <= 1:  # SPR not in danger zone
                if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                    any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')]) or \
                    (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                    any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')]):
                    if guy_to_right_bet_size:
                        if has_it_been_three_bet:
                            return 'FOLD', False
                        else:
                            return 'CALL', False  # TO DO: fold to 3-bet (e.g. if someone behind you raises or if it was 3-bet before you)

                    else:
                        return 'BET', False

        # bot_run12 - scenario4_trips_under_card_paired_with_three_or_more_overcards_nothing_complete_ob
        if (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop1 and flopped_something_weak_flop2) or \
                (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop2 and flopped_something_weak_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # I think fold to a 3-bet, you are likely not good, or there are much better spots.
                if not has_it_been_three_bet:
                    return 'CALL', False

        # semi -bluff
        # bot_run13 - scenario8_second_set_kings_noth_complete_one_flop_board_paired_low_ob
        if (any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                hand_ratings_flop1_summary.get('strong_draw'),
                hand_ratings_flop1_summary.get('monster_draw')]) and AMHOF.high_or_low_paired_board_flop2 == 'low') or \
            (any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                  hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                  hand_ratings_flop2_summary.get('strong_draw'),
                  hand_ratings_flop2_summary.get('monster_draw')]) and AMHOF.high_or_low_paired_board_flop1 == 'low'):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flush_completed_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet):

        # exploit
        if AMHOF.is_flush_completed_on_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')]) or \
            AMHOF.is_flush_completed_on_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')]):
            if no_players_to_act_ahead_of_me <= 0:
                if not guy_to_right_bet_size:
                    if my_SPR >= 4:
                        return 'BET', False  # fold to any resistance

            # Add later, just play nuts for now
            # else:
            #     # TO DO: if last to act bets, and I have flush and something decent on other board, call to see what happens on turn
            #     # typically if they don't have it, they will check the turn
            #     # Need functionality to detect if last to act bets, so add this later
            #     pass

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
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    else:
                        if my_SPR >= 4 or my_SPR <= 1:
                            return 'CALL', False  # definitely fold to 3-bet
                else:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False  # fold to 3-bet

            # Add later, just play nuts for now
            # else:
            #     # fold to any bet OOP, there are much better spots
            #     # unless last to act is betting, then can bluff catch?
            #     # but need to functionality to detect last to act betting.
            #     pass

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_nut_house(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet, no_players_in_pot):

        if AMHOF.nut_house_on_flop1 and AMHOF.nut_house_on_flop2:
            return 'BET', True

        if (AMHOF.nut_house_on_flop1 and any([
                         hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')])) or \
                (AMHOF.nut_house_on_flop2 and any([
                         hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')])):
            return 'BET', True  # bet get it in

        if (AMHOF.nut_house_on_flop1 and hand_ratings_flop2_summary.get('weak_draw')) or \
            (AMHOF.nut_house_on_flop2 and hand_ratings_flop1_summary.get('weak_draw')):
            if no_players_to_act_ahead_of_me <= 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
            return 'CALL', False  # I think I would call a three-bet, actually maybe I will, leave it for now.

        # nut house one flop, but nothing on other flop and that flop nothing is completed
        if AMHOF.nut_house_on_flop1 and AMHOF.nothing_completed_flop2:
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # I think even 3-bet I would call but leave here for now
                    return 'CALL', False
            else:
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False

        if AMHOF.nut_house_on_flop2 and AMHOF.nothing_completed_flop1:
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    return 'CALL', False
            else:
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False

        # check/folding, hand not strong enough to continue
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def check_vid_scenario(self, AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                               SPR_of_table, my_position, player_plaques, no_players_in_pot,
                               hand_ratings_flop1_summary, hand_ratings_flop2_summary):
        """This function will cover the flop scenarios from the videos I've recorded playing.
        More description of these hands in test_videos_scenarios/test_late_December_2024.py"""

        # Scenario2; trips one board and nut flush draw other
        if (AMHOF.flopped_trips_flop1 and AMHOF.nut_flush_draw_flop2) or \
                (AMHOF.flopped_trips_flop2 and AMHOF.nut_flush_draw_flop1):
            if no_players_in_pot <= 3:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # Scenario3; top two pair with ace and nut flush nut wrap AKQJ10
        if (AMHOF.AKQJ10_wrap_with_flush_redraw_flop1 and AMHOF.nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_on_flop2) or \
                (AMHOF.AKQJ10_wrap_with_flush_redraw_flop2 and AMHOF.nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_on_flop1):

            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                if not has_it_been_three_bet:
                    return True, 'CALL', False

        # Scenario4; scenario4_monster_draw_plus_weak_draw_someone_bet_flop_SPR_4_above_call
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and
            AMHOF.flopped_nut_straight_on_open_or_non_rainbow_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and
            AMHOF.flopped_nut_straight_on_open_or_non_rainbow_flop1):
            if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:
                return True, 'BET', False
            else:
                if not has_it_been_three_bet:
                    return True, 'CALL', False

        # scenario1_for_reference_only TOP SET WITH NUT FLUSH DRAW (str8 not completed) + anything rated on other board -> BET
        # (not exactly top set in the vid, but middle set and I have top pair - not sure if I should rate this as top set)
        if (AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.flopped_nut_flush_draw_flop1 and not AMHOF.is_straight_completed_on_flop1 and
            any([hand_ratings_flop2_summary.get(rated) for rated in hand_ratings_flop2_summary])) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.flopped_nut_flush_draw_flop2 and not AMHOF.is_straight_completed_on_flop2 and
                    any([hand_ratings_flop1_summary.get(rated) for rated in hand_ratings_flop1_summary])):
            return True, 'BET', True

        # scenario6_nut_straight_closed_and_nut_wrap_plus_flush_draw_ob
        # my bot already bets, but does not check raise - but in the vid I check raised and won everything hu.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and
            AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2) or \
           (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and
             AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1):
            return True, 'BET', True

        return False, 'no_vid_scenario_met', False

    def bot_run_scenarios(self, AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                          my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                          SPR_of_table, my_position, player_plaques, no_players_in_pot,
                          hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                          pot_size, total_pot_including_bets, flopped_something_weak_flop1, flopped_something_weak_flop2):
        """This function will cover the flop scenarios from the bot_runs I've recorded.
           More description of these hands in test_bot_runs/test_late_December_2024.py"""

        # bot_run1 (I think it's bot_run1) Scenario1; Nut flush draw + other board not completed,
        # SPR_before_bet >= 10, someone bet, and either multiple callers or players to act ahead; CALL the bet
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if (total_pot_including_bets > 2 * pot_size) or no_players_to_act_ahead_of_me >= 1:
                    if my_SPR_before_any_betting >= 10:
                        return True, 'CALL', False

        # bot_run2 scenario1_nut_house_with_nut_flush_draw_and_something_made_ob
        if (AMHOF.nut_house_on_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and any([AMHOF.flopped_what_set_flop2,
                                                                                     AMHOF.any_two_pair_flop2,
                                                                                     AMHOF.overpair_on_flop2])) or \
            (AMHOF.nut_house_on_flop2 and AMHOF.flopped_nut_flush_draw_flop1 and any([AMHOF.flopped_what_set_flop1,
                                                                                      AMHOF.any_two_pair_flop1,
                                                                                      AMHOF.overpair_on_flop1])):
            return True, 'BET', True

        # bot_run7 scenario1_nut_flush_both_boards_nut_wrap_one_and_top_pair_ob
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and \
                AMHOF.nut_flush_draw_suit_on_flop1 == AMHOF.nut_flush_draw_suit_on_flop2:
            if AMHOF.flopped_nut_wrap_on_any_flop1 or AMHOF.flopped_nut_wrap_on_any_flop2:
                return True, 'BET', True

        # bot_run7 scenario2_nut_flush_draw_with_good_pot_odds
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.is_board_paired_on_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.is_board_paired_on_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 4 and my_SPR <= 3:
                        # my_SPR <= 3 is important; this guarantees a few players called and pot odds is good!
                        return True, 'CALL', False

        # bot_run7 scenario4_middle_set_straight_made_have_something_ob
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.is_flush_draw_on_flop1 and AMHOF.flopped_what_set_flop1 in ('top', 'middle') and
            AMHOF.nothing_completed_flop2 and flopped_something_weak_flop2) or \
           (AMHOF.is_straight_completed_on_flop2 and AMHOF.is_flush_draw_on_flop2 and AMHOF.flopped_what_set_flop2 in ('top', 'middle') and
            AMHOF.nothing_completed_flop1 and flopped_something_weak_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR >= 9:  # see comments of test why 9.
                    if no_players_to_act_ahead_of_me <= 1:
                        return True, 'CALL', False

        # bot_run13 - scenario9_AKQJ10_wrap_both_flops_both_rainbow_flops
        if AMHOF.flopped_nut_wrap_on_rainbow_board_flop1 and AMHOF.flopped_nut_wrap_on_rainbow_board_flop2:
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                if not has_it_been_three_bet:
                    return True, 'CALL', False
                else:
                    # I think I would still call a 3-bet?
                    return True, 'CALL', False

        # bot_run13 - scenario9_5_nut_wrap_both_flops_and_flush_draw_if_flush_draw_avail
        if (AMHOF.flopped_nut_wrap_on_rainbow_board_flop1 or (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.is_flush_draw_on_flop1 and AMHOF.flopped_any_flush_draw_flop1)) and \
            (AMHOF.flopped_nut_wrap_on_rainbow_board_flop2 or (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.is_flush_draw_on_flop2 and AMHOF.flopped_any_flush_draw_flop2)):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        return False, 'no_bot_run_scenario_met', None

    def analyse_action_on_flop(self, my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                               my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                               hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                               SPR_of_table, my_position, player_plaques, no_players_in_pot,
                               pot_size, total_pot_including_bets):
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
        """

        # These are just to say that I have literally anything on one flop of the flops, which could turn
        # into something decent on turn; it is to help situation where I have monster on other board.
        # But if I have literally nothing on one flop, then even monster but non-nutted on other board worth folding
        # Includes: any_two_pair, any_flush_draw, any_set_on_any_board, any_straight_or_wrap_draw
        flopped_something_weak_flop1 = any([AMHOF.flopped_any_two_pair_flop1, AMHOF.flopped_any_flush_draw_flop1,
                                            AMHOF.flopped_what_set_flop1, AMHOF.flopped_any_straight_or_wrap_draw_flop1,
                                            AMHOF.flopped_pair_of_aces_one_toned_or_dry_flop1])
        flopped_something_weak_flop2 = any([AMHOF.flopped_any_two_pair_flop2, AMHOF.flopped_any_flush_draw_flop2,
                                            AMHOF.flopped_what_set_flop2, AMHOF.flopped_any_straight_or_wrap_draw_flop2,
                                            AMHOF.flopped_pair_of_aces_one_toned_or_dry_flop2])

        # TO DO: If my SPR is <= 1 on the flop, then pot and go all in regardless, too shallow to do anything else
        # need to be careful, if it is multiway the pot could be quite big relative to your stack, so maybe only
        # if it is heads up go in regardless - LEAVE THIS FOR NOW.
        # breakpoint()
        # Check vid scenario
        met_vid_scenario, vid_action, vid_check_raise = self.check_vid_scenario(AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                        my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                                        SPR_of_table, my_position, player_plaques, no_players_in_pot,
                                                                        hand_ratings_flop1_summary, hand_ratings_flop2_summary)

        if met_vid_scenario:
            return vid_action, vid_check_raise

        # Bot_run scenarios
        met_bot_run_scenario, br_action, br_check_raise = self.bot_run_scenarios(AMHOF, guy_to_right_bet_size,
                                                                        no_players_to_act_ahead_of_me,
                                                                        my_SPR, my_SPR_before_any_betting,
                                                                        extra_information, has_it_been_three_bet,
                                                                        SPR_of_table, my_position, player_plaques,
                                                                        no_players_in_pot,
                                                                        hand_ratings_flop1_summary,
                                                                        hand_ratings_flop2_summary,
                                                                        pot_size, total_pot_including_bets,
                                                                        flopped_something_weak_flop1, flopped_something_weak_flop2)
        if met_bot_run_scenario:
            return br_action, br_check_raise

        # From bot review 4, where the SPR of opponents are 1.5 or less.
        # Can get it in with a lot less equity wise. e.g. suited to almost the nuts on both boards
        if all(SPR_of_table[opp] <= 2.5 for opp in SPR_of_table if opp != my_position):
            if (AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_second_nut_flush_draw_flop1) and \
                    (AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2):
                return 'BET', True

        # 0.5
        # N.B. Second argument returned is whether to check-raise
        if hand_ratings_flop1_summary.get('made_hand_wont_change') or hand_ratings_flop2_summary.get('made_hand_wont_change'):
            return 'BET', True

        # Don't change the below order of function for complete boards; the more 'complete' stuff should come first.
        # Because it definitely matters more in some sense.

        # Treat board pairing separately
        if AMHOF.is_board_paired_on_flop1 or AMHOF.is_board_paired_on_flop2:
            return self.board_paired_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                             my_SPR, my_SPR_before_any_betting, extra_information,
                                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                                             has_it_been_three_bet, no_players_in_pot)
        # Treat flush completing separately
        if AMHOF.is_flush_completed_on_flop1 or AMHOF.is_flush_completed_on_flop2:
            return self.flush_completed_on_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                             my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                             hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet)

        # Treat top set nothing completed separately
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return self.flopped_top_set_no_made_straight_or_flush(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                                   my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                                   hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                   AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                   my_SPR, my_SPR_before_any_betting, has_it_been_three_bet)

        # Treat nut flush draw with any set separately
        if AMHOF.flopped_any_set_nut_flush_draw_flop1 or AMHOF.flopped_any_set_nut_flush_draw_flop2:
            return self.flopped_any_set_nut_flush_draw_flop(my_hand_rating_made_on_flop1, my_hand_rating_made_on_flop2,
                                                            my_hand_rating_draw_on_flop1, my_hand_rating_draw_on_flop2,
                                                            hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                            my_SPR, my_SPR_before_any_betting, has_it_been_three_bet)

        # BELOW deals with all scenarios where nothing completed on BOTH flops

        """
        (R)!!! 
        KEEP IN MIND THE RULE ABOUT BETTING DRAWS OOP:
        # - if I am last to act I can be more aggro with draws. 
        # The less I am in position better to take a free card and get there THEN bet!!! 
        # Because with the former there is more fold equity.
        """

        # 1 + anything (except 3, then call a BET or BET if checked to me)
        if hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop2_summary.get('made_nuts_but_vulnerable'),
                                                                                   hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop2_summary.get('monster_draw')]):
            return 'BET', True
        if hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop1_summary.get('made_nuts_but_vulnerable'),
                                                                                   hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop1_summary.get('monster_draw')]):
            return 'BET', True
        if (hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop2_summary.get('weak_draw')) or \
                (hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop1_summary.get('weak_draw')):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # 1.5 + 1.5
        if hand_ratings_flop1_summary.get('made_nuts_but_vulnerable') and hand_ratings_flop2_summary.get('made_nuts_but_vulnerable'):
            return 'BET', True

        # 2 + (2 / 3.5 / 4) or 1.5 + (2 / 3.5 / 4)
        if (hand_ratings_flop1_summary.get('made_hand_but_pot_dominated') or hand_ratings_flop1_summary.get('made_nuts_but_vulnerable')) and \
                any([hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_flop2_summary.get('strong_draw'),
                     hand_ratings_flop2_summary.get('monster_draw')]):
            if no_players_to_act_ahead_of_me == 0:
                if not self.guy_to_right_bet_size:
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'BET', False
                else:  # TO DO: Add fold to 3-bet here DONE
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False
            else:
                if not self.guy_to_right_bet_size:
                    return 'CALL', False  # checking, OOP you do not want to BET if you have unsure hand
                else:  # TO DO: Add fold to 3-bet here DONE
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False
        if (hand_ratings_flop2_summary.get('made_hand_but_pot_dominated') or hand_ratings_flop2_summary.get('made_nuts_but_vulnerable')) and \
                any([hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_flop1_summary.get('strong_draw'),
                     hand_ratings_flop1_summary.get('monster_draw')]):
            if no_players_to_act_ahead_of_me == 0 or my_SPR >= 15:
                if not self.guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    # Not sure whether I should go with it, if it has been 3-bet!
                    # if my_SPR >= 4 or my_SPR <= 1:
                    #     return 'CALL', False
            else:
                if not self.guy_to_right_bet_size:
                    return 'CALL', False  # checking, OOP you do not want to BET if you have unsure hand
                else:
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    if my_SPR >= 4 or my_SPR <= 1:
                        return 'CALL', False

        # 3.5 + 4
        if ((hand_ratings_flop1_summary.get('strong_draw') and hand_ratings_flop2_summary.get('monster_draw')) or
                (hand_ratings_flop2_summary.get('strong_draw') and hand_ratings_flop1_summary.get('monster_draw'))):
            if no_players_to_act_ahead_of_me <= 1:
                if not self.guy_to_right_bet_size:
                    # can be more aggro later, lets take the free card
                    # TO DO: add SPR consideration so that if opp check raises I have implied odds to call.
                    return 'BET', False
                else:
                    # I am calling a bet or checking if I am last to act
                    if has_it_been_three_bet:
                        return 'FOLD', False
                    if my_SPR >= 3:  # not between 1 and 4, you want implied odds!
                        return 'CALL', False

        # 4 + 4
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop2_summary.get('monster_draw'):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False  # even three bets I would call and go with, with two monster draws

        # bot_run7 scenario3_nut_flush_draw_some_wrap_noth_completed_ob
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.nothing_completed_flop2) or \
                (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if not has_it_been_three_bet:
                    if my_SPR >= 12:
                        return True, 'CALL', False

        # bot_run12_flop - monster_draw_SPR_greater_than_four_facing_bet
        if hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop2_summary.get('monster_draw'):
            if my_SPR_before_any_betting >= 4 and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run12_flop - scenario2_strong_draw_and_weak_draw_in_position_full_ring (bet below)
        # bot_run12_flop - scenario5_strong_and_weak_draw_last_to_act_bet_but_not_three_bet (call below)
        if (hand_ratings_flop1_summary.get('strong_draw') or hand_ratings_flop2_summary.get('weak_draw')) or \
                (hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop1_summary.get('weak_draw')):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run12_flop - scenario3_top_set_on_straight_made_board_SPR_greater_than_four_last_to_act_facing_bet
        if (AMHOF.flopped_top_set_on_made_straight_flop1 and (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2 or any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary))) or \
                (AMHOF.flopped_top_set_on_made_straight_flop2 and (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1 or any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary))):
            if no_players_to_act_ahead_of_me <= 1:
                if my_SPR_before_any_betting >= 4:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # video Scenario1; top two with ace on both boards; both boards one-toned
        if AMHOF.flopped_top_two_pair_on_flop1 and AMHOF.flopped_top_two_pair_on_flop2:
            if AMHOF.flop1_one_toned and AMHOF.flop2_one_toned:
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return True, 'CALL', False

        # bot_run13 - scenario6_top_two_pair_dry_board_with_top_pair_ace_ob_one_toned_straight
        if (AMHOF.dry_flop1 or AMHOF.flop1_one_toned) and (AMHOF.dry_flop2 or AMHOF.flop2_one_toned):
            # Top two pair one flop and other flop pair of ace
            # Or top two pair with an ace and any two pair ob
            if ((AMHOF.flopped_top_two_pair_on_flop1 or AMHOF.flopped_top_two_pair_on_flop2) and
                ((14 in AMHOF.flop1_nums and 14 in self.num_list) or (14 in AMHOF.flop2_nums and 14 in self.num_list))) or \
            (((AMHOF.flopped_top_two_pair_on_flop1 and 14 in AMHOF.flop1_nums) and AMHOF.flopped_any_two_pair_flop2) or
                    (AMHOF.flopped_top_two_pair_on_flop2 and 14 in AMHOF.flop2_nums and AMHOF.flopped_any_two_pair_flop1)):
                if no_players_to_act_ahead_of_me <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # check folding, hand not strong enough
        if not self.guy_to_right_bet_size:
            print('everyone checked behind me, so I am checking')
            logger.info('everyone checked behind me, so I am checking')
            return 'CALL', False
        else:
            print('someone bet, my hand is not strong enough to continue')
            logger.info('someone bet, my hand is not strong enough to continue')
            print(f'player_plaques looks like {player_plaques}')
            return 'FOLD', False

    #     Reminder for CHECK-RAISING ON THE FLOP**:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
