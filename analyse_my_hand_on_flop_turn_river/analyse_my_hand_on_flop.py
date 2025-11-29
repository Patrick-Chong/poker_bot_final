import logging

logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class AnalyseFlopDecision:

    def __init__(self, guy_to_right_bet_size, pot_size,
                 my_position, num_list, suit_list, big_blind):

        self.pot_size = pot_size
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list
        self.big_blind = big_blind

    def flopped_nut_house(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                          AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                          extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                          has_it_been_three_bet, no_players_in_pot, my_SPR_before_any_betting,
                          highest_SPR_of_other_players_in_pot, in_position, highest_spr_of_bettors_and_callers,
                          am_i_in_position_to_bettor,
                          ):

        # I have nut house on at least one flop, SPR shallow, definitely just go with it.
        # N.B. On the flop SPR of 2.5 is generally very shallow, so get it in with nut house.
        if my_SPR_before_any_betting <= 2.5 or highest_SPR_of_other_players_in_pot <= 2.5:
            return 'BET', False

        # new_bot_run25_scenario7; special case came across once or twice from memory
        # where I have the nut house on one flop and other flop is not completed
        # and a short stack BETs, I should RAISE; short stacks in <= 3 SPR
        if (AMHOF.flopped_nut_house_on_flop1 and AMHOF.nothing_completed_flop2) or (
                AMHOF.flopped_nut_house_on_flop2 and AMHOF.nothing_completed_flop1):
            # TODO: come back if this causes issues, I can kinda see some situations, but mostly should be okay given short stack
            if guy_to_right_bet_size and highest_spr_of_bettors_and_callers <= 3 and my_SPR_before_any_betting >= 9:
                return 'BET', True

        # rr1_flop scenario6 I have nut house (tcp) non-shared in position to bettor,
        # if others behind me should just call rather than raise, you want more players in!
        # Can't think of a scenario where I would want to raise. Draw heavy heads up maybe?
        # I think overall better to call.
        # After some thought if SPR between 1 and 6, and heads up, then raise and try get it in
        # TODO: don't like leaving higher SPR with just nothing completed; add more? Otherwise there are better spots;
        #   it can never be horrible tbf, as long as you check your cards aren't paired in your hand
        if AMHOF.flopped_nut_house_not_shared_flop1 or AMHOF.flopped_nut_house_not_shared_flop2:
            if no_players_in_pot == 2:
                if my_SPR_before_any_betting <= 6 and highest_SPR_of_other_players_in_pot <= 6:
                    # Idea here is to raise and get it in before turn changes or completes something on other board, where opp is drawing!
                    if (AMHOF.flopped_nut_house_not_shared_flop1 and AMHOF.nothing_completed_flop2) or \
                            (AMHOF.flopped_nut_house_not_shared_flop2 and AMHOF.nothing_completed_flop1):
                        return 'BET', False
            if no_players_in_pot > 2 and guy_to_right_bet_size:
                return 'CALL', False
            else:
                return 'BET', False

        # bot_run63_scenario2 flopped nut 'locked' house on one of the flops
        # bot_run60_scenario7 I have lots of backdoors and flush draw on other flop -> GET IT IN
        # LOCKED nut house (where paired card is 10 or higher and non-paired 9 or higher) and nothing completed other board
        if (AMHOF.flopped_locked_nut_house_on_flop1 and AMHOF.nothing_completed_flop2) or (
                AMHOF.flopped_locked_nut_house_on_flop2 and AMHOF.nothing_completed_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if (AMHOF.flopped_locked_nut_house_on_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                    (AMHOF.flopped_locked_nut_house_on_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
                    # Getting it in
                    return 'BET', False
                # Only can be here if it was raised and I have nothing rated one flop other flopped locked house, call at least I reckon
                # new_bot_run37_scenario3; you most definitely DO NOT want to get it in, because you are getting rolled to someone who also has nut house
                # look at the showdown of this hand! I don't hate a call though, on the turn it will say a lot; if he bets again you can fold unless you hit something
                # rated on the other board. If he checks you have a window on the river to BET.
                # TODO: add scenario, where heads up and opp checks on the turn and we are on the river. I should BET heads up.
                if not has_it_been_three_bet:
                    return 'CALL', False

        if AMHOF.flopped_locked_nut_house_on_flop1 or AMHOF.flopped_locked_nut_house_on_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            flop1_conditions = (
                    AMHOF.flopped_any_flush_draw_flop2 or
                    AMHOF.flopped_backdoor_wrap_on_flop2 or
                    AMHOF.flopped_top_two_pair_flop2 or
                    any(hand_ratings_flop2_summary.values()) or
                    flopped_something_weak_flop2)
            flop2_conditions = (
                    AMHOF.flopped_any_flush_draw_flop1 or
                    AMHOF.flopped_backdoor_wrap_on_flop1 or
                    AMHOF.flopped_top_two_pair_flop1 or
                    any(hand_ratings_flop1_summary.values()) or
                    flopped_something_weak_flop1)
            if (flop1_conditions and AMHOF.flopped_locked_nut_house_on_flop2) or (flop2_conditions and AMHOF.flopped_locked_nut_house_on_flop1):
                return 'BET', False

        # Nut house with something strong on the other flop.
        # bot_run2 scenario1_nut_house_with_nut_flush_draw_and_something_made_ob
        if (AMHOF.flopped_nut_house_on_flop1 and any(hand_ratings_flop2_summary.get(key) for key in [
            'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])) or \
           (AMHOF.flopped_nut_house_on_flop2 and any(hand_ratings_flop1_summary.get(key) for key in [
            'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])):
            return 'BET', True

        # new_bot_run2 scenario1 nut house one flop other flop straight/wrap draw with flush draw
        # or straight/wrap draw with two pair or better
        # DO NOT MOVE DOWN, it was flowing through the weak_draw below code; but straight + flush draw other flop should get it in, in these circumstances.
        if (AMHOF.flopped_nut_house_on_flop1 and (AMHOF.flopped_any_flush_draw_flop2 and (AMHOF.flopped_any_straight_or_wrap_draw_flop2 or AMHOF.flopped_any_two_pair_flop2 or AMHOF.flopped_what_set_flop2))) or \
              (AMHOF.flopped_nut_house_on_flop2 and (AMHOF.flopped_any_flush_draw_flop1 and (AMHOF.flopped_any_straight_or_wrap_draw_flop1 or AMHOF.flopped_any_two_pair_flop1 or AMHOF.flopped_what_set_flop1))):
            return 'BET', False

        # It was flowing through directly below this;
        # new_bot_run14 scenario16;
        # nut house with top pair, open-ended straight draw on rainbow flop and two cards above 10, and ACE in my hand
        # GET IT IN.
        if (AMHOF.flopped_nut_house_on_flop1 and AMHOF.is_flop2_rainbow and AMHOF.flopped_any_straight_or_wrap_draw_flop2 and
             sum(num >= 10 for num in self.num_list) >= 2 and 14 in self.num_list and AMHOF.flop2_nums[0] in self.num_list and AMHOF.nothing_completed_flop2) or \
              (AMHOF.flopped_nut_house_on_flop2 and AMHOF.is_flop1_rainbow and AMHOF.flopped_any_straight_or_wrap_draw_flop1 and
                sum(num >= 10 for num in self.num_list) >= 2 and 14 in self.num_list and AMHOF.flop1_nums[0] in self.num_list and AMHOF.nothing_completed_flop1):
            return 'BET', False

        # bot_run40_scenario5
        # Nut house + weaker draw on other flop
        if AMHOF.flopped_nut_house_on_flop1 and hand_ratings_flop2_summary.get('weak_draw') or \
                AMHOF.flopped_nut_house_on_flop2 and hand_ratings_flop1_summary.get('weak_draw'):
            # Not so sure about this one, if someone bets odds are they have the nut house
            # There are better spots where I have something strong on BOTH boards.
            if guy_to_right_bet_size and am_i_in_position_to_bettor and not has_it_been_three_bet:
                return 'CALL', True
            if guy_to_right_bet_size:
                if highest_spr_of_bettors_and_callers <= 4:  # short-stack, I should go all in.
                    return 'BET', False
            else:
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run13_scenario2; it was running through code directly below this;
        # Nut house with 4 or more overs;
        # other flop is rainbow, and I have two pair with top pair, and top pair is ace
        # SPR between myself and opp who bet is <= 7.5
        if (AMHOF.flopped_nut_house_on_flop1 and sum(num >= AMHOF.flop1_nums[2] for num in self.num_list) >= 4 and
                self.num_list[0] == 14 and AMHOF.flopped_two_pair_with_top_pair_flop2 and AMHOF.is_flop2_rainbow) or \
              (AMHOF.flopped_nut_house_on_flop2 and sum(num >= AMHOF.flop2_nums[2] for num in self.num_list) >= 4 and
                self.num_list[0] == 14 and AMHOF.flopped_two_pair_with_top_pair_flop1 and AMHOF.is_flop1_rainbow):
            if my_SPR_before_any_betting <= 7 or highest_SPR_of_other_players_in_pot <= 7:
                return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Nut house + nothing completed on other flop and I have nothing on other flop
        if (AMHOF.flopped_nut_house_on_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_house_on_flop2 and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        if my_SPR_before_any_betting <= 4 or highest_SPR_of_other_players_in_pot <= 4:
                            return 'BET', False
                        # Fold to three-bet, someone has same house, but maybe keep it here as CALL?
                        return 'CALL', False
            else:
                # Same as above but I am OOP here
                if not guy_to_right_bet_size:
                    # nut house one flop and other not completed, I think okay to bet, be careful if raised though
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # Fold to three-bet, likelihood someone has same nut house, and I am OOP here.
                        return 'CALL', False

        # bot_run35_scenario1 nut house one flop other flop straight is completed but I have nothing.
        # This is also a general cover.
        if AMHOF.flopped_nut_house_on_flop1 or AMHOF.flopped_nut_house_on_flop2:
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # Careful here, only reason I am continuing is because I have position,
                        # There are much better spots because if we are here my hand on non-paired board is weak, otherwise
                        # it would have ran through a scenario above
                        return 'CALL', False

        # check/folding, hand not strong enough to continue
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def low_spr_strat_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                              AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                              my_SPR_before_any_betting, extra_information,
                              flopped_something_weak_flop1, flopped_something_weak_flop2,
                              has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                              highest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                              chips_detection, my_position, SPR_of_table_not_including_me,
                              highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                              in_position):

        # NOTE: WE ARE IN THIS FUNCTION if my_SPR_before_any_bet or the highest_SPR_of_opp in pot is <= 4.5

        # dr4 scenario2 nut straight closed one flop, other flop rainbow flop with top pair (or any two pair) and open-ended straight draw
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.is_flop2_rainbow and AMHOF.flopped_open_ended_nut_straight_draw_flop2 and
                (AMHOF.flopped_any_two_pair_flop2 or AMHOF.flop2_nums[0] in self.num_list)) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.is_flop1_rainbow and AMHOF.flopped_open_ended_nut_straight_draw_flop1 and
                (AMHOF.flopped_any_two_pair_flop1 or AMHOF.flop1_nums[0] in self.num_list)):
            if not guy_to_right_bet_size:
                return True, 'BET', False

        return False, '', ''


    def board_paired_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR_before_any_betting, extra_information,
                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                             highest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                             chips_detection, my_position, SPR_of_table_not_including_me,
                             highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                             in_position, pos_of_bettors_and_callers, flopped_something_strong_flop1,
                             flopped_something_strong_flop2):

        # if SPR is <= 1; if I have any sort of house or trips -> BET and get it in
        # Will be more for opponent having short stack, mine will never be this low on the flop**
        if my_SPR_before_any_betting <= 1.5 or highest_SPR_of_other_players_in_pot <= 1.5:
            if any([
                AMHOF.flopped_trips_flop1, AMHOF.flopped_trips_flop2,
                AMHOF.flopped_underhouse_flop1, AMHOF.flopped_underhouse_flop2,
                AMHOF.flopped_house_with_overhouse_avail_flop1, AMHOF.flopped_house_with_overhouse_avail_flop2,
                AMHOF.flopped_nut_house_lower_card_paired_flop1, AMHOF.flopped_nut_house_lower_card_paired_flop2,
                AMHOF.flopped_nut_house_on_flop1, AMHOF.flopped_nut_house_on_flop2,
                AMHOF.flopped_locked_nut_house_on_flop1, AMHOF.flopped_locked_nut_house_on_flop2,
                AMHOF.flopped_trips_tcp_not_shared_flop1, AMHOF.flopped_trips_tcp_not_shared_flop2,
                AMHOF.flopped_trips_bcp_not_shared_flop1, AMHOF.flopped_trips_bcp_not_shared_flop2,
                AMHOF.flopped_trips_bcp_flop1, AMHOF.flopped_trips_bcp_flop2
            ]):
                return 'BET', False

        # Treat nut house separately
        if AMHOF.flopped_nut_house_on_flop1 or AMHOF.flopped_nut_house_on_flop2:
            return self.flopped_nut_house(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                          AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                          extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                                          has_it_been_three_bet, no_players_in_pot, my_SPR_before_any_betting,
                                          highest_SPR_of_other_players_in_pot, in_position, highest_spr_of_bettors_and_callers,
                                          am_i_in_position_to_bettor)

        # dr3_scenario8 locked_nut_house_with_overhouse_avail, high SPR both myself and opp, should call once and see what happens on the turn
        # TODO: add considerations on other flop too; in this scenario other board paired too but i have second nut flush draw on it, if it is good.
        if AMHOF.flopped_locked_nut_house_with_overhouse_avail_flop1 or AMHOF.flopped_locked_nut_house_with_overhouse_avail_flop2:
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 20 and lowest_spr_of_bettors_and_callers >= 20:
                    return 'CALL', False

        # bot_run113 scenario7 I have nut house bottom card paired on one flop
        if AMHOF.house_bcp_not_shared_flop1 or AMHOF.house_bcp_not_shared_flop2:
            # Only bet out in position, and fold to raises.
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # If I have something very strong on other board it's worth continuing as someone could be
            # playing the other board.
            if (AMHOF.house_bcp_not_shared_flop2 and any(hand_ratings_flop1_summary.get(key) for key in [
                'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])) or \
               (AMHOF.house_bcp_not_shared_flop1 and any(hand_ratings_flop2_summary.get(key) for key in [
                'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run8 scenario2_trips_top_card_paired_fourth_card_on_other_flop
        # I am only losing if someone has the under-house on the flop I have trips on
        if (AMHOF.flopped_trips_tcp_not_shared_flop1 and (AMHOF.nothing_completed_flop2 or any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]))) or \
                (AMHOF.flopped_trips_tcp_not_shared_flop2 and (AMHOF.nothing_completed_flop1 or any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary]))):
            if my_SPR_before_any_betting <= 3 or highest_SPR_of_other_players_in_pot <= 3:
                return 'BET', False

            # I have trips on top card paired flop and the fourth card to make trips is on the other flop!
            # I think the only caution is if other flop is completed. But even then I'd get it in.
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if not has_it_been_three_bet:
                        if (flopped_something_strong_flop1 and AMHOF.flopped_trips_tcp_not_shared_flop2) or (flopped_something_strong_flop2 and AMHOF.flopped_trips_tcp_not_shared_flop1):
                            return 'BET', False  # likely getting it in, so make sure I am NOT dominated and have something strong**
                    else:
                        return 'BET', True
            else:
                # new_bot_run37_scenario2; trips_tcp_non_shared one flop and other inside straight draw and flush draw above 10;
                # But as long as other board is not completed, it is checked to you, you want to BET.
                # SPR is like 6 in this case if it has been 3-bet and multi-way , you want to get it in, on any SPR actually
                # as long as other board not completed.
                # TODO: N.B. that in this case paired card is J, which is quite high, if it was e.g. 4 4 3, that is a different story imo
                #   ALSO it is rainbow the paired board, but even if not I like a BET
                if (AMHOF.flopped_trips_tcp_not_shared_flop1 and AMHOF.nothing_completed_flop2) or \
                        (AMHOF.flopped_trips_tcp_not_shared_flop2 and AMHOF.nothing_completed_flop1):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if (AMHOF.flopped_trips_tcp_not_shared_flop1 and ((AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2) and AMHOF.flopped_any_flush_draw_flop2)) or \
                                (AMHOF.flopped_trips_tcp_not_shared_flop2 and ((AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1) and AMHOF.flopped_any_flush_draw_flop1)):
                            return 'BET', False


        # Same as above but IF OTHER FLOP IS completed, play with more caution and hit the house first before going ham
        if (AMHOF.flopped_trips_tcp_not_shared_flop1 and (AMHOF.is_board_paired_on_flop2 or AMHOF.is_flush_completed_on_flop2)) or \
                (AMHOF.flopped_trips_tcp_not_shared_flop2 and (AMHOF.is_board_paired_on_flop1 or AMHOF.is_flush_completed_on_flop1)):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                # I have trips one flop and something rated on other flop that is completed
                if (AMHOF.flopped_trips_tcp_not_shared_flop1 and (any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or AMHOF.flopped_any_flush_flop2) or \
                        (AMHOF.flopped_trips_tcp_not_shared_flop2 and (any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop2_summary]) or AMHOF.flopped_any_flush_flop1)):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
            # FOLD if it is bet before me and I have absolutely nothing on completed flop, my hand is weak.

        # bot_run22_scenario4_trips_underpaired_non_shared
        # BET from any position if raised lean towards fold, I wanted to continue if other board I have
        # something strong but don't think I want to unless SPR is low.
        # Final thoughts are that this is a small/medium pot hand.
        # I don't want to go crazy as I could be dominated.
        if AMHOF.flopped_trips_bcp_not_shared_flop1 or AMHOF.flopped_trips_bcp_not_shared_flop2:
            if in_position:
                if not guy_to_right_bet_size:
                    # If not in position, check, and once it has checked around, on the turn you can BET
                    # Better to make sure no one has anything :) It's how you would play it if you had the nuts.
                    return 'BET', False
            if my_SPR_before_any_betting <= 2 or highest_SPR_of_other_players_in_pot <= 2:
                return 'BET', False

        # dr1_flop_scenario10 I have trips tcp 5 overcards (N.B. 4 overcards is 50% to hit by river)
        # Other board I have closed nut straight (AKQJ10), there is a flush draw that I don't have
        # dr3_flop_scenario2
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_nut_straight_flop2) or \
            (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_nut_straight_flop1):
            if not guy_to_right_bet_size:
                return 'BET', True
            else:
                # if the straight board is closed and no flush draw, then get it in (or if flush draw and i have it, get it in)
                # OR as in dr3_scenario6 I have nut straight and any (top in this case) set.
                if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and (AMHOF.is_flop1_rainbow or AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_what_set_flop1)) or \
                        (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and (AMHOF.is_flop2_rainbow or AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_what_set_flop2)):
                    return 'BET', False
                # otherwise CALL to check that I still have nuts on the straight board, idea is to get it in on turn with NUTs + DRAW
                # Even if 3-bet I am calling off, I have way too much equity
                return 'CALL', False
        # Same as above but 3 overcards;


        # bot_run22_1_scenario2_ I have trips tcp 4 overs, and other board trips 4 overs bcp.
        # It's BET but not 3-bet. I should definitely call at least once regardless of SPR (it is roughly 5 SPR between us)
        # I think the trips bcp, no need overs, is enough to continue codewise. Can change it later.
        # TODO: enough to get it in? I prefer call but I would get it in, especially if hu.
        # Nahh play equity, call is better if no need to go in; you could have a better hand (made house).
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_trips_flop2) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_trips_flop1):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet:
                    return 'CALL', False
            else:
                # new_bot_run14_scenario11 trips bcp other flop with 2 overs to non-paired card;
                # TODO: can code this out specifically, but I think having trips above is enough to bet if no one bet!
                return 'BET', False

        # Same as above; 4 or more overcard tcp trips one flop
        # Other one nut wrap any flush draw, or 10 or higher flush draw and any wrap nothing completed OR nut wrap on rainbow
        # BET -> GET IT IN
        # dr3_scenario4 5 overcards trips tcp, with nut wrap, two backdoor flush draws
        # TODO: if nut wrap any flush draw, can be dominated? Reconsider but I'm happy with getting the others in
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and (
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_any_flush_draw_flop2) or
                (AMHOF.flopped_flush_draw_above_ten_flop2 and AMHOF.flopped_any_wrap_draw_flop2) or
                (AMHOF.flopped_nut_wrap_on_rainbow_flop2 and (AMHOF.over_pair_non_completed_flop2 or AMHOF.flopped_top_two_pair_flop2 or AMHOF.flopped_backdoor_nut_flush_draw_flop2 or AMHOF.flopped_two_backdoor_flush_draws_flop2)))
        ):
            return 'BET', True
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and (
                (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_any_flush_draw_flop1) or
                (AMHOF.flopped_flush_draw_above_ten_flop1 and AMHOF.flopped_any_wrap_draw_flop1) or
                (AMHOF.flopped_nut_wrap_on_rainbow_flop1 and (AMHOF.over_pair_non_completed_flop1 or AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_backdoor_nut_flush_draw_flop1 or AMHOF.flopped_two_backdoor_flush_draws_flop1)))
        ):
            return 'BET', True

        # dr2_scenario1 trips tcp four or more overs, other flop nothing completed
        # I am IP to bettor, SPR of myself and opp betting >= 3.
        # SHOULD CALL at least for sure
        # N.B. If I am OOP, then there are better spots to continue
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                if my_SPR_before_any_betting >= 4 and lowest_spr_of_bettors_and_callers >= 4:
                    return 'CALL', False

        # new_bot_run14_scenario8; same as above basically but I have any flush draw on non-paired flop
        # Checked to me in any position -> BET.
        # If 3-bet after I BET, and after I call I have at least SPR of 1 on the turn, then call
        # otherwise fold.
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.nothing_completed_flop2 and AMHOF.flopped_any_flush_draw_flop2) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.nothing_completed_flop1 and AMHOF.flopped_any_flush_draw_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet and am_i_in_position_to_bettor:
                    # N.B. If OOP, my hand isn't super strong, if 3-bet I am likely no good, so fold, I think.
                    return 'CALL', False

        # new_bot_run21_scenario6; trips tcp with 4 or more over, other flop flush completed and I have 10 or higher made flush
        # I reckon I should CALL at least one bet, and if I hit nut house on turn, then happy to get it in
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_flush_above_ten_flop2) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_flush_above_ten_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if guy_to_right_bet_size:
                # N.B. just by checking singular BET it won't be huge, you know it.
                if not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run9_1_scenario2 trips 4 overcards, and other board one-toned straight, and I have two pair with top pair above 10
        # full-ring checked to me; I should BET for sure
        # Call a bet if I am IP to bettor or raise if I am OOP to bettor
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_two_pair_with_top_pair_flop2 and AMHOF.flop2_nums[0] >= 10 and AMHOF.flop2_one_toned) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_two_pair_with_top_pair_flop1 and AMHOF.flop1_nums[0] >= 10 and AMHOF.flop1_one_toned):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if am_i_in_position_to_bettor:
                    return 'CALL', False
                else:
                    if not has_it_been_three_bet:
                        # I don't mind a call if it's been 3-bet, I am not folding too much equity I believe
                        return 'BET', False

        # dr17_scenario3 identical to the above, but on non-paired flop I have inside straight draw and two
        # backdoor flush draws; OR code out
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_two_backdoor_flush_draws_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.is_flop2_rainbow) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_two_backdoor_flush_draws_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.is_flop1_rainbow):
            if guy_to_right_bet_size and am_i_in_position_to_bettor:
                # I prefer calling if IP and someone betting into me if I don't have nuts on either board
                # if OOP then just get it in, equity I am doing just fine
                return 'CALL', False
            return 'BET', True
        # 1) Not a real scenario, but follow on from above, if I had straight draw on rainbow flop, I would call 3-bet too.
        # 2) new_bot_run8_scenario1; exactly this scenario was hit, but I have middle wrap (i.e. not the worst one)
        # The takeaway is that if SPR <= 4, then just get it in.
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_any_straight_or_wrap_draw_flop2 and AMHOF.is_flop2_rainbow) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_any_straight_or_wrap_draw_flop1 and AMHOF.is_flop1_rainbow):
            if my_SPR_before_any_betting <= 4 or highest_SPR_of_other_players_in_pot <= 4:
                return 'BET', False
            # Not folding even to 3-bet, happy to get it in equity wise
            if guy_to_right_bet_size and am_i_in_position_to_bettor:
                return 'CALL', False
            return 'BET', False

        # old_bot_run5_scenario5; trips 4 or more overs, other board is paired and I have overpair to it
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.overpair_on_flop2 and any(num >= 12 for num in AMHOF.list_of_nums_pairs_in_my_hand)) or \
                (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.overpair_on_flop1 and any(num >= 12 for num in AMHOF.list_of_nums_pairs_in_my_hand)):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # dr3_scenario2; trips tcp with 3 overcards; other flop nut straight closed rainbow -> GET IT IN.
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and (
                AMHOF.is_flop2_rainbow or AMHOF.flopped_any_flush_draw_flop2)) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and (
                AMHOF.is_flop1_rainbow or AMHOF.flopped_any_flush_draw_flop1)):
            return 'BET', True

        # Semi-bluff/Value;
        # new_bot_run23_scenario7; flopped nut straight closed
        # trips bcp other flop (I have 2 overs, but no need to code this I think)
        # if raised I fold.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flopped_trips_bcp_flop2) or \
              (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and AMHOF.flopped_trips_bcp_flop1):
            if my_SPR_before_any_betting >= 9:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Semi-bluff/Value; - very similar to above
        # new_bot_run23_scenario8; bottom set with second nut flush draw on non-paired flop
        # and trips bcp (with one over but no need to code this)
        # old_bot_run6_1_scenario2 trips bcp other flop top set nothing complete
        if (AMHOF.flopped_trips_bcp_flop2 and (
                AMHOF.flopped_what_set_flop1 and AMHOF.flopped_second_nut_flush_draw_flop1) or AMHOF.flopped_top_set_no_made_flush_straight_flop1) or \
           (AMHOF.flopped_trips_bcp_flop1 and (
                AMHOF.flopped_what_set_flop2 and AMHOF.flopped_second_nut_flush_draw_flop2) or AMHOF.flopped_top_set_no_made_flush_straight_flop2):
            if my_SPR_before_any_betting >= 9 and am_i_in_position_to_bettor:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # Trips top card paired 3 or more overs + nut flush or nut wrap draws other board
        # bot_run113_scenario1 I have trips tcp one flop and other I have above 10 high flush draw with inside straight draw
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            # I am IP
            if in_position or am_i_in_position_to_bettor:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # If someone 3-bets they have nut house, so your other hand needs to be VERY strong to continue.
                        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and (hand_ratings_flop2_summary.get('monster_draw') or AMHOF.flopped_top_set_no_made_flush_straight_flop2)) or \
                            (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and (hand_ratings_flop1_summary.get('monster_draw') or AMHOF.flopped_top_set_no_made_flush_straight_flop1)):
                            return 'BET', False
            # I am OOP
            else:
                if guy_to_right_bet_size:
                    # Only continue if I have something strong on other board; if three bet, still strong enough to call if drawing to nuts on
                    # non-paired board
                    if (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and any(hand_ratings_flop1_summary.get(key) for key in [
                        'made_hand_unlikely_to_change', 'strong_draw', 'monster_draw'])) or \
                            (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and any(hand_ratings_flop2_summary.get(key) for key in [
                                'made_hand_unlikely_to_change', 'strong_draw', 'monster_draw'])):
                        return 'CALL', False
                    elif (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and hand_ratings_flop1_summary.get('made_hand_but_pot_dominated')) or \
                            (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and hand_ratings_flop2_summary.get('made_hand_but_pot_dominated')):
                        if not has_it_been_three_bet:
                            # If I don't improve on turn -> FOLD.
                            return 'CALL', False

            # Trips with 3 or more overcards, with either set or monster draw - equity wise I'm doing fine getting it in
            if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and
                any([AMHOF.flopped_what_set_flop2 or hand_ratings_flop2_summary.get('monster_draw')])) or \
                    (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and
                     any([AMHOF.flopped_what_set_flop1 or hand_ratings_flop1_summary.get('monster_draw')])):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False

        # bot_run7 scenario5 trips on both boards, one top card paired and other non-top card paired
        # To generalise, let's say if trips both boards, then bet if not bet.
        # If bet, call. If three bet, only call if you have top card paired trips with 3 or more overs on one of the flops.
        if AMHOF.flopped_trips_tcp_flop1 and AMHOF.flopped_trips_tcp_flop2:
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # Fold to 3-bet be tighter, if someone three bets, odds are they have house already.
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if AMHOF.flopped_trips_tcp_three_more_overcards_flop1 or AMHOF.flopped_trips_tcp_three_more_overcards_flop2:
                            # I have enough equity to get it in; odds are opp doesn't have trips on both boards!
                            return 'BET', False
        
        # All scenarios with NON-NUTTED houses: 1) under-house, 2) trips, 3) nut house with over-house avail
        # I am IP
        if in_position:
            if not guy_to_right_bet_size:
                if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_tcp_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2) or \
                   (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_tcp_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1):
                    # TODO: I think I should add here to only bet if the pot is not huge, it could be if it was 3-bet pre_flop
                    # but then again would I not want to bet even moreso if I hit something decent after it was 3-bet preflop?
                    if my_SPR_before_any_betting >= 3.5 and highest_SPR_of_other_players_in_pot >= 3.5:
                        return 'BET', False
            else:
                if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2 or any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                   (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1 or any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
                    if am_i_in_position_to_bettor and guy_to_right_bet_size and not has_it_been_three_bet:
                        if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                            # Play tighter; fold to any 3-bets, someone most likely has house
                            # FOLD if opp bets again on turn
                            return 'CALL', False

        # I AM OOP
        else:
            # bot_run32_scenario2 trips low card paired, only 2 overs. Top set nothing complete ob
            # I am OOP here, more than one player ahead of me to act
            if ((AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_tcp_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and
                    AMHOF.flopped_top_set_no_made_flush_straight_flop2) or \
               ((AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_tcp_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and
                    AMHOF.flopped_top_set_no_made_flush_straight_flop1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # Definitely fold to 3-bet with board paired
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
                # If I am OOP, better to check and take a free card and only BET if I hit house on board I have top set
        
        # bot_run42_scenario3 similar to above but I have monster draw on other flop
        # My logic is if straight completed where I have monster draw -> GET IT IN as someone
        # could have bet with nut straight.
        # If not nut straight completed, be more careful as someone could have over-house or nut house
        if (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop1 and hand_ratings_flop2_summary.get('monster_draw')) or \
            (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop2 and hand_ratings_flop1_summary.get('monster_draw')):
            if (AMHOF.is_board_paired_on_flop1 and AMHOF.is_straight_completed_on_flop2) or \
                    (AMHOF.is_board_paired_on_flop2 and AMHOF.is_straight_completed_on_flop1):
                # TODO: reconsider the below - I could be getting rolled here, and I dont want any of these situations
                if not guy_to_right_bet_size:
                    if in_position:
                        return 'BET', True
                else:
                    if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                        return 'CALL', False
            else:
                if not guy_to_right_bet_size:
                    if in_position:
                        return 'BET', True
                else:
                    if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                        return 'CALL', False

        # SEMI-Bluff
        # late_December_2024 Scenario2; trips one board and nut flush draw other
        if (AMHOF.flopped_trips_flop1 and AMHOF.flopped_nut_flush_draw_flop2) or \
                (AMHOF.flopped_trips_flop2 and AMHOF.flopped_nut_flush_draw_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # I am drawing thin if opp has house already, consider folding here
                        if my_SPR_before_any_betting >= 3.5 and (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5):
                            return 'CALL', False
        
        # semi -bluffs
        # bot_run13 - scenario8_second_set_kings_noth_complete_one_flop_board_paired_low_ob
        if ((AMHOF.high_or_low_paired_board_flop2 == 'low' and
                 any(hand_ratings_flop1_summary.get(rating) for rating in
                     ['made_hand_unlikely_to_change', 'strong_draw', 'monster_draw'])) or
            (AMHOF.high_or_low_paired_board_flop1 == 'low' and
                 any(hand_ratings_flop2_summary.get(rating) for rating in
                     ['made_hand_unlikely_to_change', 'strong_draw', 'monster_draw']))):
            # Proceed only if there are at most 3 players in the pot and 1 or fewer players left to act
            if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run41_scenario5 I have nut flush, other flop paired two people showing interest and highest SPR <= 5 between me and opps
        if (AMHOF.flopped_nut_flush_flop1 and AMHOF.is_board_paired_on_flop2) or (AMHOF.flopped_nut_flush_flop2 and AMHOF.is_board_paired_on_flop1):
            if my_SPR_before_any_betting <= 4 or highest_SPR_of_other_players_in_pot <= 4:
                if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                    return 'BET', False
                else:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False
                    # I think fold to a three-bet? But maybe not since only way we are here is if I bet and someone raised!
                    # Call it off if SPR <= 5?
                    # As long as it wasn't me that bet or 3-bet I would call a 3-bet? Because it means more than one person interested in pot.
                    return 'CALL', False

        # bot_run81_scenario3 nut house with overhouse avail one flop other flop inside straight draw to nut straight
        # with second nut flush draw.
        if (AMHOF.flopped_house_with_overhouse_avail_flop1 and AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2) or \
            (AMHOF.flopped_house_with_overhouse_avail_flop2 and AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # SEMI-BLUFF, monster draw one flop and other flop paired, checked to me in IP -> BET
        # Note initially I play this with any board pair - it is much better/scarier for opp if bottom card paired.
        if ((hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change')) and AMHOF.high_or_low_paired_board_flop2=='low') or \
                ((hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change')) and AMHOF.high_or_low_paired_board_flop1=='low'):
            # If not short-handed take free card, the latter is more in line with playing with equity but I like semi-bluffing
            if in_position:
                if my_SPR_before_any_betting >= 3 and highest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # SEMI-BLUFF (heads up)
        # new_bot_run5_scenario3 same as the above basically but top card paired instead of bottom card paired
        # And we are heads up checked to me; I have monster draw on the other flop, but nothing on the paired.
        if ((hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change')) and AMHOF.is_board_paired_on_flop2) or \
                ((hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change')) and AMHOF.is_board_paired_on_flop1):
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF
        # bot_run12 - scenario4_trips_under_card_paired_with_three_or_more_over-cards_nothing_complete_ob
        # bot_run28_scenario5 trips with 3 over-cards and nothing much on ob
        # dr1_flop scenario9 - doesn't work out because guy in position raised I am second last to act, but it's not bad :)
        if (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop1 and flopped_something_weak_flop2) or \
                (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop2 and flopped_something_weak_flop1):
            # TO BE CLEAR: This is a one and done type deal - if anyone bets behind me -> FOLD.
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Semi bluff
        # bot_run42 scenario1 A Q Q ; I have Q only and IP, and other flop not completed
        if (AMHOF.flopped_trips_flop1 and AMHOF.high_or_low_paired_board_flop1 == 'low' and AMHOF.flop1_nums[0] in (14, 13, 12) and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_trips_flop2 and AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOF.flop2_nums[0] in (14, 13, 12) and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size and ((highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                    return 'BET', False

        # SEMI-bluffing
        # bot_run63_scenario7 I am in position nut flush one board and other is paired
        # The point of this is to call if there are multiple players interested; say at least one caller before me
        # Only call if SPR's are >= 3.5 and at least one calers to the bet aside from me, and it has not been 3-bet.
        if (AMHOF.flopped_nut_flush_flop1 and (any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]) or AMHOF.nothing_completed_flop2)) or \
                (AMHOF.flopped_nut_flush_flop2 and (any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary]) or AMHOF.nothing_completed_flop1)):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5) and my_SPR_before_any_betting >= 3.5:
                    if sum(chips_detection[bet] for bet in chips_detection) >= 2:
                        return 'BET', False

        # SEMI-bluffing
        # bot_run96_scenario7 I am IP board paired one flop and I have top set nothing complete on other flop
        # If checked to me and I am last to act -> BET
        # If there is one caller and it has not been 3-bet, worth calling once if SPR is 'high', say 3.5 or more
        if (AMHOF.is_board_paired_on_flop1 and AMHOF.flopped_top_set_no_made_flush_straight_flop2) or \
            (AMHOF.is_board_paired_on_flop2 and AMHOF.flopped_top_set_no_made_flush_straight_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5) and my_SPR_before_any_betting >= 3.5:
                    if sum(chips_detection[bet] for bet in chips_detection) >= 2:
                        return 'CALL', False

        # Similar to the above, but difference is that the board is low-card paired and checked to me in position
        # it is short-handed, I have top set no made straight or flush -> BET
        # Initially wrote the below from the scenario above, but a real scenario came up later see the extension below
        if (AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flopped_top_set_no_made_flush_straight_flop2) or \
            (AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOF.flopped_top_set_no_made_flush_straight_flop1):
            if in_position:
                if not guy_to_right_bet_size and my_SPR_before_any_betting >= 3 and highest_SPR_of_other_players_in_pot >= 3:
                    return 'BET', False

        # dr1_flop_scenario3 I have nut house with overhouse avail, and top set noth complete other board
        # Similar to above scenairo but I have something on paired board
        if (AMHOF.flopped_house_with_overhouse_avail_flop1 and AMHOF.flopped_top_set_no_made_flush_straight_flop2) or \
                (AMHOF.flopped_house_with_overhouse_avail_flop2 and AMHOF.flopped_top_set_no_made_flush_straight_flop1):
            # TODO: I believe is someone has overhouse, then it's just a cooler, but I want to call to keep opponent in
            # But if I am OOP, then Raise it and get it in.
            if guy_to_right_bet_size and am_i_in_position_to_bettor:
                return 'CALL', False
            else:
                return 'BET', False

        # dr1_flop_scenario4 very similar to above; nut house with overhouse avail, on other flop
        # Nothing completed and all I have is top pair; why I am coding this is because SPR of opp is 2.4ish
        # If anything less than 3 and nothing completed on other board or I have anything weak on other board -> CALL/BET
        # and get it in
        if (AMHOF.flopped_house_with_overhouse_avail_flop1 and (any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary) or AMHOF.nothing_completed_flop2)) or \
                (AMHOF.flopped_house_with_overhouse_avail_flop2 and (any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary) or AMHOF.nothing_completed_flop1)):
            if guy_to_right_bet_size:
                if highest_spr_of_bettors_and_callers <= 3:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False
                    else:
                        if has_it_been_three_bet:
                            # Initially was going to raise here, but
                            # you don't want to hit the scenario where someone behind you has a large stack and raises it
                            # if they do then you can get away from it; and we won't be here because the SPR of bettors and callers will be > 3
                            # TODO: ADDED later: new_bot_run29_scenario3; i lost quite a bit because of this
                            #   I think if it has been 3-bet I need to have something rated or fold. SO ADDING THIS
                            if ((any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary) and AMHOF.flopped_house_with_overhouse_avail_flop1) or
                                    (any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary) and AMHOF.flopped_house_with_overhouse_avail_flop2)):
                                return 'CALL', False
                        else:
                            return 'CALL', False

            else:
                return 'BET', False

        # bot_run6_recent Similar-ish to the above house with overhouse avail, but it is closed, K 10 10.
        # Other board paired too and I have flush draw above 10, but it's paired so it won't count this as things stand,
        # But I'm adding an extra thing so it is detected
        if (AMHOF.flopped_locked_nut_house_with_overhouse_avail_flop1 and AMHOF.flopped_flush_draw_above_ten_with_board_pair_flop2) or \
                (AMHOF.flopped_locked_nut_house_with_overhouse_avail_flop2 and AMHOF.flopped_flush_draw_above_ten_with_board_pair_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                # TODO: is it a cooler if someone has overhouse? Should I add SPR? But then what on the turn if they BET?
                return 'CALL', False
            else:
                return 'BET', False

        # SEMI-bluff calling
        # bot_run119_scenario1 top two pair nut flush draw one flop
        # other flop is paired and I have overpair to it. It is only BET and not 3-bet
        # Crucially I am last to act!
        # Also important SPR >= 6 for me and bettor and say non-paired card is <= 7 (so turn card likely to be higher)
        if AMHOF.high_or_low_paired_board_flop1=='high' or AMHOF.high_or_low_paired_board_flop2=='high':
            if (AMHOF.is_board_paired_on_flop1 and AMHOF.flop1_nums[2] <= 7 and AMHOF.overpair_on_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.flopped_nut_flush_draw_flop2) or \
                    (AMHOF.is_board_paired_on_flop2 and AMHOF.flop2_nums[2] <= 7 and AMHOF.overpair_on_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.flopped_nut_flush_draw_flop1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if am_i_in_position_to_bettor and not has_it_been_three_bet and guy_to_right_bet_size:
                    # If I am not IP it is not very attractive!
                    if my_SPR_before_any_betting >= 6 and highest_SPR_of_other_players_in_pot >= 6:
                        return 'CALL', False

        # bot_run119_scenario2 trips tcp with 4 or more overcards, and top two pair on
        # other flop nothing completed ; I prefer to take free card, and only bet in position - my trips is still only a draw
        # and the two pair may be no good.
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # board paired will not be dry so it will be other flop if either is dry
                        # dr1_scenario11; read test notes, better to check raise OOP because it will be hard to play on turn if I don't hit something
                        # I've given this thought - it is correct.
                        if (AMHOF.dry_flop1 or AMHOF.dry_flop2) and not am_i_in_position_to_bettor:
                            return 'BET', False
                        return 'CALL', False
            if guy_to_right_bet_size and not has_it_been_three_bet:
                # Only worth continuing if SPR is high enough, to add I am in position continue only?
                if (highest_spr_of_bettors_and_callers >= 3.5 or lowest_spr_of_bettors_and_callers >= 3.5) and my_SPR_before_any_betting >= 3.5:
                    return 'CALL', False

        if AMHOF.list_of_nums_pairs_in_my_hand:
            # dr1_flop_scenario1 in test_detection_rec
            # Top set one flop, other flop low card paired and I have two overpairs higher than paired card
            if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.high_or_low_paired_board_flop2=='low' and \
                sum(num > AMHOF.flop2_nums[1] for num in AMHOF.list_of_nums_pairs_in_my_hand) >= 2:
                # A long as my_SPR_before betting is >= 13 it's okay? - no need to check theirs I reckon
                if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 13:
                    return 'CALL', False
            if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.high_or_low_paired_board_flop1=='low' and \
                sum(num > AMHOF.flop1_nums[1] for num in AMHOF.list_of_nums_pairs_in_my_hand) >= 2:
                # A long as my_SPR_before betting is >= 13 it's okay? - no need to check theirs I reckon
                if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 13:
                    return 'CALL', False

            # dr1_flop_scenario2 low card paired board, other paired card on other board, and I have overpair to it
            # I have nut flush draw and overpair to other board where nothing is completed
            # I am last to act and checked to me, everyone's SPR is >=3 -> BET
            if (AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flop1_nums[1] in AMHOF.flop2_nums and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.over_pair_non_completed_flop2) or \
                    (AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOF.flop2_nums[1] in AMHOF.flop1_nums and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.over_pair_non_completed_flop1):
                if no_players_to_act_ahead_of_me == 0 and lowest_SPR_of_other_players_in_pot >= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # from test_random scenario1; I have nut flush, someone bet (1/3 in this case but any normal bet)
        # other flop I have trips bcp. Should defo call at least, if not raise.
        # Don't like raise, prefer to call, only better on the paired board will call the raise, better to call as there is a chance I 3/4 opp
        if (AMHOF.flopped_nut_flush_flop1 and AMHOF.flopped_trips_flop2) or \
                (AMHOF.flopped_nut_flush_flop2 and AMHOF.flopped_trips_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
            # TODO: add if it's been 3-bet and more than heads up then call or if stacks are shallow?

        # new_bot_run30_scenario17;
        # I have nut flush one flop, other flop is high card paired
        # in this case min bet and a call and it is on me, should 100% call any bet as long as not 3-bet.
        if AMHOF.flopped_nut_flush_flop1 or AMHOF.flopped_nut_flush_flop2:
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run21_1_recent scenario1 I have house overhouse avail, the house is 'completed', i.e. non-paired card is Q or higher
        # other board is quite dry, nothing completed.
        # Short stack that I am IP to BET's, it is full ring. The pot is small
        if (AMHOF.flopped_locked_house_bcp_above_queen_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_locked_house_bcp_above_queen_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting > 10* highest_spr_of_bettors_and_callers:
                    return 'CALL', False

        # new_bot_run5_scenario2 both boards paired one top card one bottom card;
        # I have trips tcp with one overcard but this isn't as relevant.
        # This is a semi-bluff; we are heads up and I am IP and checked to me -> BET
        # TODO: in this case the other paired flop where I have nothing on is highly paired K Q Q,
        #  which makes it even more of a 'scarier' or you have it or you don't type situation.
        if AMHOF.is_board_paired_on_flop1 and AMHOF.is_board_paired_on_flop2:
            if AMHOF.flopped_trips_tcp_flop1 or AMHOF.flopped_trips_tcp_flop2:
                if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # new_bot_run9_2_scenario2 second nut flush last to act full-ring.
        # other flop is paired (tcp) but I have nothing.
        # Checked to me -> BET and fold to any raise
        if (AMHOF.flopped_second_nut_flush_flop1 and AMHOF.is_board_paired_on_flop2) or \
            (AMHOF.flopped_second_nut_flush_flop2 and AMHOF.is_board_paired_on_flop1):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run9_2_scenario3
        # full-ring I am last to act (or importantly in position to bettor)
        # I have trips tcp with 4 or more overs on one flop
        # other flop paired bcp and non-paired card is low (below 7)
        # SPR between me and bettor is >= 6
        # CALL the bet.
        if (AMHOF.flopped_trips_tcp_four_more_overcards_flop1 and AMHOF.high_or_low_paired_board_flop2=='low' and AMHOF.flop2_nums[2] <= 7) or \
            (AMHOF.flopped_trips_tcp_four_more_overcards_flop2 and AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flop1_nums[2] <= 7):
            if guy_to_right_bet_size:
                if am_i_in_position_to_bettor and not has_it_been_three_bet:
                    return 'CALL', False
            else:
                if no_players_to_act_ahead_of_me == 0:
                    return 'BET', False

        # new_bot_run13_scenario4 flopped top set one toned flop;
        # other flop bottom card paired and I have two overpairs.
        # it's been BET but no 3-bet and EITHER
        # two players already in pot OR two left to act behind me.
        # OR I am hu with opp and non-paired card is < 7.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and
                AMHOF.high_or_low_paired_board_flop2=='low' and AMHOF.flopped_two_overpairs_on_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and
                AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flopped_two_overpairs_on_flop1):
            if guy_to_right_bet_size and my_SPR_before_any_betting >= 3:
                if [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2 or no_players_to_act_ahead_of_me >= 2:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                elif am_i_in_position_to_bettor:
                    if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop2_nums[2] < 7) or \
                        (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop1_nums[2] < 7):
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # new_bot_run22_scenario4 same scenario as above, but rather than two overpairs, I have the unpaired card.
        # And say the unpaired card is >= 10
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and
            AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOF.flop2_nums[0] in self.num_list) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and
                 AMHOF.high_or_low_paired_board_flop1 == 'low' and AMHOF.flop1_nums[0] in self.num_list):
            if in_position and my_SPR_before_any_betting >= 4:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # new_bot_run_scenario2 trips bcp both flops, the one I have trips on is closed,
        # i.e. non-paired card is 10 or higher
        # do only if last to act, be a bit tighter since if someone IP to you can make it difficult
        if (AMHOF.flopped_trips_bcp_flop1 and AMHOF.flop1_nums[0] >= 11 and AMHOF.high_or_low_paired_board_flop2=='low') or \
            (AMHOF.flopped_trips_bcp_flop2 and AMHOF.flop2_nums[0] >= 11 and AMHOF.high_or_low_paired_board_flop1=='low'):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF;
        # old_bot_run5_scenario12; trips bcp and non-paired card is A or K
        # other board is paired too, <= 4 players in pot I am last to act and checked to me
        if (AMHOF.flopped_trips_bcp_flop1 and AMHOF.flop1_nums[0] in [14, 13] and AMHOF.is_board_paired_on_flop2) or \
            (AMHOF.flopped_trips_bcp_flop2 and AMHOF.flop2_nums[0] in [14, 13] and AMHOF.is_board_paired_on_flop1):
            if no_players_in_pot <=4 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run_scenario4 trips tcp three or more overs
        # other flop flush completed, and I have nut flush blocker.
        # TODO: can add more scenarios later if opp bets and I am IP to them worth calling if SPR permits
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and AMHOF.flopped_nut_flush_blocker_flop2) or \
            (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and AMHOF.flopped_nut_flush_blocker_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF
        # trips tcp 3 or more overs;
        # other flop I have nothing but it is paired (tcp) in this case
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and AMHOF.is_board_paired_on_flop2) or \
                (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and AMHOF.is_board_paired_on_flop1):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF
        # new_bot_run25_scenario2
        # trips bcp - I have one over but doesn't matter so much.
        # Other flop AKQJ10 straight completed and I have second nut flush draw
        # Checked to me IP, should bet as a semi-bluff.
        if (AMHOF.is_straight_completed_on_flop1 and sum(num in [14, 13, 12, 11, 10] for num in AMHOF.flop1_nums) == 3 and
                AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.flopped_trips_bcp_flop2) or \
            (AMHOF.is_straight_completed_on_flop2 and sum(num in [14, 13, 12, 11, 10] for num in AMHOF.flop2_nums) == 3 and
                AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.flopped_trips_bcp_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF
        # new_bot_run30_scenario4;
        # short-handed last to act, nut flush draw one flop noth completed
        # other flop bcp (I have blocker to the non-paired card but short handed not as crucial)
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop1 and AMHOF.high_or_low_paired_board_flop2=='low') or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop2 and AMHOF.high_or_low_paired_board_flop1=='low'):
            if no_players_in_pot <= 3:
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False
            else:
                if in_position:
                    if (AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.flop1_nums[0] in AMHOF.num_list) or \
                        (AMHOF.high_or_low_paired_board_flop2=='low' and AMHOF.flop2_nums[0] in AMHOF.num_list):
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # SEMI-BLUFF CALLING SHORT STACK (SPR <= 1.5 on flop) - after some thought <= 3 is fine, because they can only bet 1? hmm but you want to see 2 cards
        # old_bot_run5_scenario3 opp has SPR 1.01, I have top set nut flush draw one flop, other is paired bcp and I have nothing.
        # facing a bet from this short stack and no one else has called
        # Should call and fold to a back raise.
        # After some thought, I will just call a normal bet, regardless of opp's SPR and no. players in pot
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.high_or_low_paired_board_flop2 == 'low') or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.high_or_low_paired_board_flop1 == 'low'):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # SEMI-BLUFF CALL
        # new_bot_run16_scenario14; one flop board is bcp
        # I don't have anything on that flop, other flop I have top set nothing completed.
        # Someone bet, and my SPR is >= 15. Should call once.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.high_or_low_paired_board_flop2=='low') or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.high_or_low_paired_board_flop1 == 'low'):
            if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 15:
                return 'CALL', False

        # SEMI-BLUFF CATCHER board low paired all high cards one flop, other flop nothing completed
        # I am in position to bettor crucially and I have house with overhouse avail
        if (AMHOF.is_board_paired_with_all_nums_ten_or_higher_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.is_board_paired_with_all_nums_ten_or_higher_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if am_i_in_position_to_bettor:
                    return 'CALL', False

        # SEMI-BLUFF
        # old_bot_run5_scenario1
        # 3 of the nut straight blockers;
        # Other board trips tcp and non-paired card >= 11
        # I like this bet more on the turn (I think) Once everyone has checked the flop.
        if (AMHOF.three_straight_blockers_same_num_in_my_hand_flop1 and AMHOF.flopped_trips_tcp_flop2 and AMHOF.flop2_nums[2] >= 11) or \
                (AMHOF.three_straight_blockers_same_num_in_my_hand_flop2 and AMHOF.flopped_trips_tcp_flop1 and AMHOF.flop1_nums[2] >= 11):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # SEMI-BLUFF; snips2_scenario1, similar to above scenario but I have trips bcp on other flop
        # it is heads up and checked to me.
        if (AMHOF.three_straight_blockers_same_num_in_my_hand_flop1 and AMHOF.flopped_trips_flop2) or \
                (AMHOF.three_straight_blockers_same_num_in_my_hand_flop2 and AMHOF.flopped_trips_flop1):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flush_completed_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                danger_zone_spr, no_players_in_pot, highest_SPR_of_other_players_in_pot,
                                lowest_SPR_of_other_players_in_pot, in_position, am_i_in_position_to_bettor,
                                chips_detection, my_position):
        """In this function no need to consider any combinations of board pairing,
        only boards where flush completed, and other flop either:
            - nothing completed
            - flush completed
            - straight completed
        """
        # I have SECOND nut flush and something decent on other board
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
            if my_SPR_before_any_betting <= 1.5 or highest_SPR_of_other_players_in_pot <= 1.5:
                # 2 is chosen at a whim - can change later if this is ridiculous
                return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 5 and highest_SPR_of_other_players_in_pot >= 5:
                        return 'BET', False
                else:
                    # bluff catching with something strong on other board
                    # typically opp will check on turn if they have nothing
                    # TODO: consider removing below, I prefer to be on the safer side, but see how it plays out, especially with check on the flop
                    if my_SPR_before_any_betting >= 5 and highest_SPR_of_other_players_in_pot >= 5 and extra_information.get('checked_on_flop'):
                        if hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop2_summary.get('monster_draw') or \
                            hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') or hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'):
                            return 'CALL', False

        # bot_run60_scenario9 top set one flop, some set on flush completed board.
        # im in position and checked to me -> BET. And get it in?
        # I can never be in too bad a position equity wise
        # TODO: come back, don't love getting this in without more details!
        if (AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.nothing_completed_flop1 and AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_what_set_flop2) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.nothing_completed_flop2 and AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_what_set_flop1):
            return 'BET', False

        # See bot_run8 scenario4, I have top set on the made flush board and the flush - though having the flush doesn't matter a huge deal
        # On other flop top set and nut flush draw. Equity wise I should bet, I have just under 30%, and other flop you have a lot, at least 70?
        # So in total 50% is reached at least so you want to bet, and call any 3-bets etc, or even go all in to make it easier on turn and river.
        # TODO: add nut flush draw nut wrap to the combi below?
        if (AMHOF.flopped_any_set_nut_flush_draw_flop1 and AMHOF.flopped_any_set_on_made_flush_flop2) or \
                (AMHOF.flopped_any_set_nut_flush_draw_flop2 and AMHOF.flopped_any_set_on_made_flush_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3:
                        return 'CALL', False

        # SEMI-BLUFF, monster draw one board and other board flush completed, checked to me in IP -> BET
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.is_flush_completed_on_flop2) or \
                (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.is_flush_completed_on_flop1):
            if (highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                    # If more players take the free card and hit the nuts on the turn before betting?
                    if not guy_to_right_bet_size:
                        return 'BET', False
            # FOLD to any raises, unless SPR is super low like < 1. Then I'm priced in.

        # SEMI-BLUFF
        # bot_run63_scenario6 I have second nut flush and straight complete on other board (I don't necessarily have straight)
        # I am last to act. Should BET for value
        if (AMHOF.flopped_second_nut_flush_flop1 and (AMHOF.nothing_completed_flop2 or AMHOF.is_straight_completed_on_flop2)) or \
            (AMHOF.flopped_second_nut_flush_flop2 and (AMHOF.nothing_completed_flop1 or AMHOF.is_straight_completed_on_flop1)):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                # not bad idea to check and then bet on turn, more certain others don't have flush
                if not guy_to_right_bet_size:
                    return 'BET', False

        # semi-bluff in position
        # I just have something on other board - only semi-bluff short handed
        if AMHOF.is_flush_completed_on_flop1 and any([
                         hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')]) or \
            AMHOF.is_flush_completed_on_flop2 and any([
                         hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')]):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 3:
                        return 'BET', False

        # BLUFFING -
        # bot_run96_scenario1 I have the bare ace of flush completed and other board not completed
        # N.B. plan is to fire again on the turn if SPR >= 4 and other board pairs or still nothing completed.
        # Or if I am IP, on the turn if checked to me and SPR >= 4, then BET again
        # TODO: come back later, I'm not convinced this is optimal, better to play tight
        #  I've changed it so that I do this only IP
        # Maybe it is optimal, after above found another where I would have bet: new_bot_run16_scenario5
        # AFTER ABOVE ADDED, I ran into another scenario old_bot_run7_scenario8;
        # where I have top two pair on other flop, checked to me IP; my SPR is just less than 6, and below code had SPR of 6 before so changing it to 5.
        if my_SPR_before_any_betting >= 5:
            if (AMHOF.flopped_nut_flush_blocker_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_blocker_flop2 and AMHOF.nothing_completed_flop1):
                if not guy_to_right_bet_size and in_position:
                    return 'BET', False

        # SEMI-BLUFF
        # if I have monster draw one board and other board flush completed, checked to me in IP -> BET
        # One thing, I wouldn't want to do this if SPR was too low! (I think)
        # Just bet for now and see what happens, worst thing I have monster draw on OB
        # bot_run22 scenario7.5 monster draw one flop and other flop straight completed check to me
        if (AMHOF.is_straight_completed_on_flop1 and hand_ratings_flop2_summary.get('monster_draw')) or \
                (AMHOF.is_straight_completed_on_flop2 and hand_ratings_flop1_summary.get('monster_draw')):
            if no_players_to_act_ahead_of_me == 0  and no_players_in_pot <= 3 and (
                    (highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (
                    highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    # Make it strict, because there is good argument to take free card with a monster draw!
                    return 'BET', False


        # new_bot_run25_scenario4;
        # I have nut straight closed on rainbow flow with higher straight
        # other flop flush completed which I don't have but I have a set.
        if (AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_what_set_flop1
                and AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2) or \
            (AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_what_set_flop2
             and AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                    # multi-way likely someone has nut flush and other guy has my nut straight, so I'm in good share equity wise
                    return 'BET', False
                if am_i_in_position_to_bettor:
                    # if SPR is high I can get away on the turn? If my board pairs where I have nut straight.
                    return 'CALL', False
                else:
                    return 'BET', False

        # old_bot_run7_scenario3 extremely similar to above
        # difference is rather than set I have top two pair; and nut straight closed with top set (top set is main thing) or top set nothing completed other flop
        if (AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_any_two_pair_flop1 and AMHOF.flopped_what_set_flop2=='top' and (AMHOF.nothing_completed_flop2 or AMHOF.flopped_nut_straight_flop2)) or \
            (AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_any_two_pair_flop2 and AMHOF.flopped_what_set_flop1=='top' and (AMHOF.nothing_completed_flop1 or AMHOF.flopped_nut_straight_flop1)):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                # At least two players already in pot, OR two players left to act ahead of me
                if no_players_to_act_ahead_of_me >= 2 or [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >=2:
                    return 'CALL', False

        # SIMILAR-ish to above
        # new_bot_run30_scenario7; top set on flush completed flop
        # other flop any set on any board
        # if bet but not 3-bet then worth a call
        if (AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_what_set_flop1=='top' and AMHOF.flopped_what_set_flop2) or \
            (AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_what_set_flop2=='top' and AMHOF.flopped_what_set_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # old_bot_run6_1; I have three pair or set on flush completed flop
        # other flop closed straight and two of the nut straight nums accounted for (N.B. two of the SAME ones)
        if (AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_three_pair_flop1 and AMHOF.flopped_nut_straight_flop2 and
                AMHOF.open_or_closed_straight_flop2 and AMHOF.two_same_straight_blockers_accounted_for_flop2) or \
            (AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_three_pair_flop2 and AMHOF.flopped_nut_straight_flop1 and
                AMHOF.open_or_closed_straight_flop1 and AMHOF.two_same_straight_blockers_accounted_for_flop1):
            if in_position or (no_players_in_pot > 3 and no_players_to_act_ahead_of_me <= 2):
                if my_SPR_before_any_betting >= 11:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # SEMI BLUFF
        # new_bot_run41
        # I have THIRD nut flush, and other board I have nut straight with higher straight redraw and nut flush draw, closed flop.
        # Add scenario that I have top set, get it in.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and
                AMHOF.flopped_flush_above_ten_flop2 and AMHOF.num_list[AMHOF.suit_list.index(AMHOF.nut_flush_suit_flop2)] >= 12) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and
                AMHOF.flopped_flush_above_ten_flop1 and AMHOF.num_list[AMHOF.suit_list.index(AMHOF.nut_flush_suit_flop1)] >= 12):
            if not guy_to_right_bet_size:
                return 'BET', False

        # Same as above but I have top set on the flush completed board
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and
                AMHOF.flopped_what_set_flop2=='top') or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and
                AMHOF.flopped_what_set_flop1=='top'):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # I don't love it if three-bet (I think) or maybe I do have enough, you are drawing to the nuts
                # TODO: consider calling even if 3-bet.
                if not has_it_been_three_bet:
                    return 'CALL', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_top_set_no_made_straight_or_flush(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                  my_SPR_before_any_betting, has_it_been_three_bet,
                                                  highest_SPR_of_other_players_in_pot, no_players_in_pot, chips_detection,
                                                  am_i_in_position_to_bettor, lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers,
                                                  in_position):

        # old_bot_run6_2_scenario5; top set on any flop and two inside nut straight draws on rainbow flops and overpair (or any two pair)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.is_flop2_rainbow and AMHOF.flopped_two_inside_nut_straight_draws_on_flop2 and (
                AMHOF.overpair_on_flop2 or AMHOF.flopped_top_two_pair_flop2 or AMHOF.flopped_two_pair_with_top_pair_flop2)) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.is_flop1_rainbow and AMHOF.flopped_two_inside_nut_straight_draws_on_flop1 and (
                        AMHOF.overpair_on_flop1 or AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_two_pair_with_top_pair_flop1)):
            return 'BET', False

        # THis was sitting outside this function, so moving it in
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.is_flop2_rainbow) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.is_flop1_rainbow):
            return 'BET', True

        # I have top set nothing complete on both flops
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return 'BET', True

        # top set + something strong rated
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                                                                       hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change'),
                                                                       hand_ratings_flop2_summary.get('monster_draw')
                                                                       ])) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                                                                         hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change'),
                                                                         hand_ratings_flop1_summary.get('monster_draw')])):
            # I have nut nut basically so get as much money in as possible
            return 'BET', True

        # dr3_scenario1 'top' set noth completed one flop, and either rainbow flop or (any flush draw or straight draw)
        # other flop nut flush draw and backdoor flush draw of other suit or backdoor wrap.
        # GET IT IN, enough equity for sure
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and (AMHOF.is_flop1_rainbow or (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1)) and \
            AMHOF.flopped_nut_flush_draw_flop2 and (AMHOF.flopped_backdoor_wrap_on_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2):
            return 'BET', True
        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and (AMHOF.is_flop2_rainbow or (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2)) and \
            AMHOF.flopped_nut_flush_draw_flop1 and (AMHOF.flopped_backdoor_wrap_on_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1):
            return 'BET', True

        # rr1 scenario1 top set nothing completed on one-toned flop, other flop top two pair one-toned
        # (N.B. adding that if either are two toned, then I will only BET in position)
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_two_pair_flop2 and (AMHOF.flop1_one_toned or AMHOF.is_flop1_rainbow) and (AMHOF.flop2_one_toned or AMHOF.is_flop2_rainbow):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # Could make a case for raising? - odds are other player is drawing or they could have lower set where I have top set!
                return 'CALL', False
        # Similar to above but one of the flops is two-toned; don't need to specifically check two-toned if the above code
        # is not hit it must mean one of them is two toned
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_two_pair_flop2:
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    return 'CALL', False
            else:
                if guy_to_right_bet_size:
                    # Could make a case for raising OOP, since not great playing OOP for the rest of the hand?
                    return 'CALL', False

        # bot_run70_scenario1 top set on one toned board + straight draw
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_any_straight_draw_flop2 and AMHOF.flopped_any_flush_draw_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_any_straight_draw_flop1 and AMHOF.flopped_any_flush_draw_flop1):
            return 'BET', True
        # bot_run70_scenario1 bot this and the above scenarios are from this bot_run, this one is real above is
        # similar scenario, see comments of the test function
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_top_two_pair_flop2 and (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_any_straight_draw_flop2)) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_top_two_pair_flop1 and (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_any_straight_draw_flop1)):
            return 'BET', True

        # new_bot_run4_scenario6; this was flowing through directly below, where someone bet and I am calling IP
        # But my hand here is way too strong and I want to get it in for sure
        # Top set with above ten flush draw; other flop I have bottom set with open-ended straight draw.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1 and AMHOF.flopped_what_set_flop2 and AMHOF.flopped_nut_straight_draw_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2 and AMHOF.flopped_what_set_flop1 and AMHOF.flopped_nut_straight_draw_flop1):
            return 'BET', True

        # VERY similar to scenario directly below this
        # new_bot_run14_scenario13 top set nothing completed one-toned flop other flop I have middle set
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_what_set_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_what_set_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    # It has been 3-bet.
                    # If I have a combi of any two straight or flush draws or backdoors, then CALL; I should have at least one straight or flush draw
                    if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and [AMHOF.flopped_any_flush_draw_flop2, AMHOF.flopped_any_straight_or_wrap_draw_flop2,
                                                                               AMHOF.flopped_backdoor_some_flush_draw_flop2, AMHOF.flopped_backdoor_wrap_on_flop2].count(True) >= 2:
                        return 'CALL', False
                    if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and [AMHOF.flopped_any_flush_draw_flop1, AMHOF.flopped_any_straight_or_wrap_draw_flop1,
                                                                                 AMHOF.flopped_backdoor_some_flush_draw_flop1, AMHOF.flopped_backdoor_wrap_on_flop1].count(True) >= 2:
                        return 'CALL', False

        # top set + made_but_potential_dominated_hand
        # See bot_run8 scenario3 (I had this as directly above - but with made_but_potential_dominated_hand I don't want to get stacks in)
        # I want to see the turn cheaply or be the aggro until I know I have the best hand based on play or based on the turn card**
        # Contrary kinda to the above,
        # bot_run7_scenario3 top set noth completed one-toned straight both flops. other flop I have top two pair.
        # Argument for getting it in because someone could have smaller set on the board where I have top set.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('made_hand_but_pot_dominated')) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('made_hand_but_pot_dominated')):
            # TODO: I would say add backdoor considerations here, if I have any backdoors then worth continuing 3-bet.
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # I am OOP
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # It has been 3-bet.
                        # If I have a combi of any two straight or flush draws or backdoors, then CALL; I should have at least one straight or flush draw
                        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and [AMHOF.flopped_any_flush_draw_flop2,
                                                                                   AMHOF.flopped_any_straight_or_wrap_draw_flop2,
                                                                                   AMHOF.flopped_backdoor_some_flush_draw_flop2,
                                                                                   AMHOF.flopped_backdoor_wrap_on_flop2].count(True) >= 2:
                            return 'CALL', False
                        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and [AMHOF.flopped_any_flush_draw_flop1,
                                                                                   AMHOF.flopped_any_straight_or_wrap_draw_flop1,
                                                                                   AMHOF.flopped_backdoor_some_flush_draw_flop1,
                                                                                   AMHOF.flopped_backdoor_wrap_on_flop1].count(True) >= 2:
                            return 'CALL', False
                else:
                    # See comment of this batch of code; special case - bot_run7_recent_scenario3
                    if AMHOF.is_flop2_rainbow and AMHOF.is_flop1_rainbow and ((
                            AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_top_two_pair_flop1) or (
                            AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_two_pair_flop2)
                    ):
                        return 'BET', False
        
        # top set and nut wrap + weak_draw other flop
        # bot_run42_scenario9
        if (AMHOF.flopped_top_set_nut_wrap_flop1 and (hand_ratings_flop2_summary.get('weak_draw') or hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('monster_draw')) or
                (AMHOF.flopped_top_set_nut_wrap_flop2 and (hand_ratings_flop2_summary.get('weak_draw') or hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('monster_draw')))):
            """
            Weirdly you don't want just anything rated, because you want to be drawing on the other board! 
            """
            if guy_to_right_bet_size:
                if am_i_in_position_to_bettor:
                    return 'CALL', False
                else:
                    return 'BET', False
            return 'BET', False

        # dr17_scenario5, top set noth completed one-toned, other flop I have second nut flush draw and straight is completed that I dont have
        # I would want to bet in position and CALL a 3-bet, but NOT get it in. UNLESS I have set or two pair on the straight completed
        # board, then more than happy to get it in. INITIALLY THIS SCENARIO IS FLOWING THROUGH THE CODE BELOW THIS AND GETTING IT IN
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.is_straight_completed_on_flop2:
            if AMHOF.flopped_flush_draw_above_ten_flop2:
                if AMHOF.flopped_any_two_pair_flop2 or AMHOF.flopped_what_set_flop2:
                    # flush draw and two pair or set on straight completed flop, get it in
                    return 'BET', True
                else:
                    # only have flush draw
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            # DO I FOLD to 3-bet WITH JUST FLUSH DRAW? Not sure, I think still CALL.
                            if not has_it_been_three_bet:
                                return 'CALL', False
                            else:
                                if AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2:
                                    # Can change it later, but I think call with just flush draw still (change to nut/second nut flush draw?)
                                    return 'CALL', False
        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.is_straight_completed_on_flop1:
            if AMHOF.flopped_flush_draw_above_ten_flop1:
                if AMHOF.flopped_any_two_pair_flop1 or AMHOF.flopped_what_set_flop1:
                    return 'BET', True
                else:
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            # DO I FOLD to 3-bet WITH JUST FLUSH DRAW? Not sure, I think still CALL.
                            if not has_it_been_three_bet:
                                return 'CALL', False
                            else:
                                if AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2:
                                    # Can change it later, but I think call with just flush draw still (change to nut/second nut flush draw?)
                                    return 'CALL', False

        # bot_run12_scenario1 top set with nut flush draw one flop
        # other flop I have nut straight draw but flush draw on flop but I have ace high blocker - but no straight draw.
        # I should for sure BET.
        # DO NOT MOVE this lower, otherwise the code will run through the below scenario
        # TODO: add some wrap to below, some wrap that is not the worst wrap. I fear 7 8, and I have 4 5 6
        # TODO: a general idea; split out the worst wrap? , but then again if 7 9 and I have 5 6 8, it doesn't seem that bad.
        # N.B. TO differentiate between above two, 7 8 will always have more wraps than 7 9
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop2 and AMHOF.flopped_nut_straight_draw_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1 and AMHOF.flopped_nut_straight_draw_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # I think I am calling no matter what the bet is? my equity is too strong
                # N.B. if someone does BET if I am OOP to them, I like a raise, otherwise call IP, I make more money that way, esp if board pairs.
                if not am_i_in_position_to_bettor:
                    return 'BET', False
                else:
                    return 'CALL', False


        # top set (dry board top set kings) + strong draw (second nut flush draw with open ended straight draw);
        # also flowing through directly below this
        # new_bot_run9_2_scenario4

        # top set + weak_draw
        # bot_run13_scenario5 - top_set_noth_complete_and_weaker_draw_ob_both_flops_one_toned
        # dr17_scenario2 top set nothing compl, both flops rainbow, other flop straight completed but I have higher straight draw.
        # dr17_scenario4 top set noth compl, both flops rainbow, other flop I have open-ended straight draw, very similar to above scenario2.
        #TODO: NOTE I added that nothing completed on other board where I have weak_draw, after above scenario was added.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and (AMHOF.flop1_one_toned or AMHOF.dry_flop1) and AMHOF.nothing_completed_flop2 and hand_ratings_flop2_summary.get('weak_draw')) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and (AMHOF.flop2_one_toned or AMHOF.dry_flop2) and AMHOF.nothing_completed_flop1 and hand_ratings_flop1_summary.get('weak_draw')):
            return 'BET', True

        # VERY SIMILAR TO ABOVE - GET RID OF THIS? Only difference is two_toned
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('weak_draw') and AMHOF.flop1_two_toned) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('weak_draw') and AMHOF.flop2_two_toned):
                # the weaker my hand the more I want to play in position.
                # unless I am in position I don't think it's a good idea to bloat the pot.
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        # my top set is vulnerable, idea is to check/raise or raise the turn when
                        # board pairs or nothing completes where I have top set
                        return 'CALL', False
                    else:
                        return 'CALL', False  # I have enough equity to continue I believe, even if 3-bet.

        # bot_run74_scenario1; I have top set on two-toned flop
        # other flop I have second nut flush draw and overpair (or can be top two pair or flush and straight draw)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_two_toned and
            ((AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.overpair_on_flop2) or (AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_any_straight_draw_flop2) or AMHOF.flopped_what_set_flop2)) or \
           (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_two_toned and
            ((AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.overpair_on_flop1) or (AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_any_straight_draw_flop1) or AMHOF.flopped_what_set_flop1)):
            return 'BET', True

        # Exactly as per scenario directly below this, but I have top two pair with ace on non-complete board
        # It is not rated (maybe worth rating weaker_draw that gets stronger on turn if nothing completes?)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.top_two_pair_with_ace_or_king_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.top_two_pair_with_ace_or_king_flop1):
            return 'BET', True

        # top set + nothing completed on other board (I have nothing rated on other board)
        # overall hand isn't super strong, only be aggro in position
        # From bot_run8 scenario1_on_flop
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.nothing_completed_flop1):
            # I am in position
            if in_position:
                if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned) or \
                        (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned):
                    # If my top set is one-toned board and I am IP worth betting
                    # TODO: it is helpful to know if I have backdoor on other flop! to see whether to continue if faced with aggression
                    if not guy_to_right_bet_size:
                        return 'BET', False
            else:
                # Worth continuing if more than one other person in pot, and it hasn't been 3-bet.
                # dr3_Scenario7 top set noth complete; not much on other, inside straight draw to nuts but there's flush draw which I dont have. Both boards draw heavy.
                # But SPR permits.
                # In scenario I wrote have SPR at least 8, but I think as long as it hasn't been 3-bet I'd call.
                if not has_it_been_three_bet and (am_i_in_position_to_bettor or sum(chips_detection[bet] for bet in chips_detection) >= 2):
                    return 'CALL', False

        # bot_run43_scenario1 top set one-toned flop, other flop dry, nothing completed and I have top pair or overpair
        # should BET out even OOP.
        # TODO: rather than dry flop, change to one-toned and would be helpful again to know if I have backdoor draws
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.nothing_completed_flop2 and AMHOF.dry_flop2 and ((AMHOF.flop2_nums[0] in self.num_list) or AMHOF.overpair_on_flop2)) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.nothing_completed_flop1 and AMHOF.dry_flop1 and ((AMHOF.flop1_nums[0] in self.num_list) or AMHOF.overpair_on_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                # else:
                    #TODO: add if I have any backdoor on other flop, commenting out below so it folds for now

                    # not sure about how to react to a 3-bet, my hand is strong, but I have nothing on the other board.
                    # what I fear is someone having set on dry flop and some wrap on my flop where I have top set.
                    # then again they could have a lower set on my flop? hmmm
                    # return 'CALL', False

        # From bot_run8 scenario3_top_set_with_second_nut_straight
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_second_nut_straight_flop2:
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if AMHOF.flopped_what_set_flop2 or AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2:
                            # I THINK? - someone defo has the nut straight, but if I have a redraw.. worth calling or even getting it in
                            return 'CALL', False
        # Exactly the same as above scenario but flops switched**
        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_second_nut_straight_flop1:
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if AMHOF.flopped_what_set_flop1 or AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1:
                            # I THINK? - someone most likely has the nut straight, but if I have a redraw.. worth calling or even getting it in
                            return 'CALL', False

        # semi-bluff as blanket bet
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            if (highest_SPR_of_other_players_in_pot >= 4 and my_SPR_before_any_betting >= 4) or (highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
                    # SPR guarantees this is an okay play
                    if not guy_to_right_bet_size:
                        return 'BET', False
            if my_SPR_before_any_betting <= 1.5 or highest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False

        # dr3_scenario5 top set dry board; set of Queens
        # other flop higher than 10 flush draw and some small inside straight draw
        # Given I have top set on dry board; any semi-strong draw on other board should get it in tbh; even backdoor
        # For now, code that if top set on dry flop (it will be a high card naturally), and nothing completed on other board
        # BET and get it in?
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.dry_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.dry_flop2 and AMHOF.nothing_completed_flop1):
            # TODO: later add more details to other flop, for facing three-bet
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run7 recent top set noth completed one toned straight on this flop.
        # Other flop straight completed with flush draw, I am blocking the straight with two of the cards in my hand,
        # but this doesn't matter as much
        # SPR are high, someone bet, I am OOP with 3 other players to act. I should call at least once.
        # Let's say SPR is at least 10 for myself and bettor to continue
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.is_straight_completed_on_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.is_straight_completed_on_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 10 and lowest_spr_of_bettors_and_callers >= 10:
                if no_players_in_pot >= 3:
                    return 'CALL', False
        # bot_run24_recent scenario1 top set noth completed one-toned straight,
        # other flop closed straight completed (rainbow flop) and I am blocking two of the straight completing cards, and I have
        # a straight draw; 8 8 7 in my hand and 9 7 6 on flop
        if (AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop1 and AMHOF.two_same_straight_blockers_accounted_for_flop1 and AMHOF.is_flop1_rainbow and
                AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.is_flop2_rainbow) or \
            (AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop2 and AMHOF.two_same_straight_blockers_accounted_for_flop2 and AMHOF.is_flop2_rainbow and
                AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.is_flop1_rainbow):
            if not guy_to_right_bet_size:
                return 'BET', False

        # new_bot_run_2_scenario2 top set one flop dry board, middle set other board rainbow
        # it has been 3-bet, I should call or get it in for sure.
        # The thing is that where I have middle set (kings) there is an ace.
        # But if someone has aces then so be it, just a cooler. I need to continue or get it in. Especially since the flop where I have top set is dry;
        # in code say if it is rainbow -> CALL three bet or get it in
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.is_flop1_rainbow and AMHOF.flopped_what_set_flop2=='middle' and AMHOF.is_flop2_rainbow) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.is_flop2_rainbow and AMHOF.flopped_what_set_flop1=='middle' and AMHOF.is_flop1_rainbow):
            return 'BET', False

        # This was higher up, but getting in the way of some plays where I'd get it in, so moving this down
        # Continuation from above; it used to be part of above which is okay, but I like playing more streets rather than getting it in
        # bot_run20_scenario1 top set no made flush or straight, other flop I have nut flush draw and inside straight draw (but straight completed)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('strong_draw')):
            # Initially I was splitting it up according to if set flop was draw heavy, but I prefer if I am IP to bettor
            if guy_to_right_bet_size:
                if am_i_in_position_to_bettor:
                    return 'CALL', False
                else:
                    return 'BET', False
            else:
                return 'BET', True
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('strong_draw')):
            if guy_to_right_bet_size:
                if am_i_in_position_to_bettor:
                    return 'CALL', False
                else:
                    return 'BET', False
            else:
                return 'BET', True

        # new_bot_run13_scenario1 flopped top set one toned flush flop
        # other flop I have an overpair to the rainbow flop; two backdoor flush draw and one backdoor wrap;
        # code that if I have any two of them, including overpair, then BET / CALL a bet.
        # After above, new one found new_bot_run16_scenario8; would just BET no check raise.
        # new_bot_run30 scenario11 same as above basically, maybe a tad weaker; n.b. I didn't include rainbow below
        # TODO: I'm sure more will run through here - so keep an eye out if things need to change, as nbr30 above on the fence
        # Another one: new_bot_37_scenario1
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and
                ([AMHOF.overpair_on_flop2, AMHOF.flopped_backdoor_wrap_on_flop2, AMHOF.flopped_backdoor_some_flush_draw_flop2,
         ].count(True) >= 2 or AMHOF.flopped_two_backdoor_flush_draws_flop2)) or \
           (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and
                ([AMHOF.overpair_on_flop1, AMHOF.flopped_backdoor_wrap_on_flop1, AMHOF.flopped_backdoor_some_flush_draw_flop1,
         ].count(True) >= 2 or AMHOF.flopped_two_backdoor_flush_draws_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run13_scenario3 same flush draw on both flops, and I have baby flush draw
        # I have top set on one flop that is one toned flush
        # Other flop I have inside straight draw; any straight draw will do
        # I am third last to act in a 6-person pot
        # my SPR is 9, but code 7, no one bet, so BET, if someone bet and not 3-bet then call.
        if AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_any_flush_draw_flop2 and [
            AMHOF.nut_flush_draw_nums_on_flop1, AMHOF.nut_flush_draw_suit_on_flop1] == [
            AMHOF.nut_flush_draw_nums_on_flop2, AMHOF.nut_flush_draw_suit_on_flop2]:
            if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and (
                    AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2)) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and (
                        AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1)):
                if in_position or no_players_in_pot == 6 and no_players_to_act_ahead_of_me <= 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # new_bot_run13_scenario1 catch all;
        # if top set nothing completed one flop, other flop nothing completed but I don't have much
        # I should call at least once to see what happens on turn.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # new_bot_run37_scenario6; flopped top set nothing completed on either flops;
        # same flush draw on both flops and i have a baby of it- more acting as blockers.
        # checked to me full ring -> BET.
        # Crucially top set is above 10, but lets code aces, i don't love a bet if it's not aces.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_nums[0] == 14) or (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_nums[0] == 14):
            if AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.nut_flush_draw_suit_on_flop1 == AMHOF.nut_flush_draw_suit_on_flop2:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_nut_straight_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                     AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                     my_SPR_before_any_betting, has_it_been_three_bet,
                                     flopped_something_weak_flop1, flopped_something_weak_flop2,
                                     highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                     am_i_in_position_to_bettor, highest_spr_of_bettors_and_callers,
                                     in_position, lowest_spr_of_bettors_and_callers,
                                     SPR_of_table_not_including_me):
        """
        This function will cover cases where I flopped nut straight and OTHER BOARD IS NOTTT COMPLETE.
        Because if it was completed, it would have been picked up in a function higher up than this.
        # """

        # new_bot_run20_scenario4; come across this a few times now;
        # nut straight with AKQJ10 higher redraw (I have A K J, and board is Q 10 9)
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.AKQJ10_wrap_flop1 and ((AMHOF.AKQJ10_wrap_flop2 and AMHOF.is_flop2_rainbow) or
                (AMHOF.AKQJ10_wrap_flop2 and (AMHOF.overpair_on_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2 or AMHOF.flopped_two_pair_with_top_pair_flop2)))) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.AKQJ10_wrap_flop2 and ((AMHOF.AKQJ10_wrap_flop1 and AMHOF.is_flop1_rainbow) or
                (AMHOF.AKQJ10_wrap_flop1 and (AMHOF.overpair_on_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1 or AMHOF.flopped_two_pair_with_top_pair_flop1)))):
            return 'BET', False

        # Similar to above
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.AKQJ10_wrap_flop1 and AMHOF.any_two_straight_blockers_accounted_for_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.AKQJ10_wrap_flop2 and AMHOF.any_two_straight_blockers_accounted_for_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # dr17_scenario1 nut straight closed with 10 or higher flush draw one flop.
        # Other I have open-ended straight draw on rainbow flop
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and
            AMHOF.flopped_flush_draw_above_ten_flop1 and AMHOF.flopped_any_straight_draw_flop2 and
            AMHOF.is_flop2_rainbow) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and
                 AMHOF.flopped_flush_draw_above_ten_flop2 and AMHOF.flopped_any_straight_draw_flop1 and
                 AMHOF.is_flop1_rainbow):
            if my_SPR_before_any_betting <= 6 or SPR_of_table_not_including_me <= 6:
                return 'BET', True
            if guy_to_right_bet_size:
                if highest_SPR_of_other_players_in_pot <= 6 or highest_spr_of_bettors_and_callers <= 6:
                    return 'BET', False

        # VERY SIMILAR TO ABOVE BUT BIT DIFFERENT
        # bot_run23_scenario2 both flops rainbow I have nut straight closed on flop other i have
        # nut open-ended straight draw and overpair
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and
            AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.overpair_on_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and
                 AMHOF.is_flop2_rainbow and AMHOF.is_flop1_rainbow and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.overpair_on_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # I would call even a 3-bet. Too much equity :)
                return 'CALL', False

        # new_bot_run20 scenario1;
        # Similar to below which it was flowing through
        # I have nut straight closed on one flop (there is a flush draw that I don't have)
        # Other flop I have nut flush draw, overpair and inside straight draw to the nuts.
        # I should check raise and get it in for sure.
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.overpair_on_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.overpair_on_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1):
            return 'BET', True

        # Bot_run41_scenario1 - nut straight one flop, and overpair with (two) inside straight draws on other flop; I am IP
        # If both boards rainbow -> GET IT ALL IN ; even if nut straight is open
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.overpair_on_flop2) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.overpair_on_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow:
                            # Nut straight could be open, but equity wise it's still okay
                            return 'BET', False
            if not am_i_in_position_to_bettor:
                if guy_to_right_bet_size:
                    if AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow:
                        # Nut straight could be open, but equity wise it's still okay
                        return 'BET', False
                    if not has_it_been_three_bet:
                        return 'CALL', False
            # I AM OOP
            else:
                if guy_to_right_bet_size:
                    if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.is_flop1_rainbow) or \
                            (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.is_flop2_rainbow):
                        return 'BET', True
                    else:
                        if not has_it_been_three_bet:
                            # CALL, if your straight is still good on turn, you may hit nuts on other board, or
                            # have something made and a good draw! -> THEN CAN GET IT IN
                            return'CALL', False
                        # if it's been 3-bet and the flop where I have nut straight is draw heavy, then FOLD is best.

        # bot_run60_scenario10 same as below scenario, but I have nut CLOSED straight one flop
        # other flop is one-toned and I have nut flush draw
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flop2_one_toned and AMHOF.flopped_nut_flush_draw_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flop1_one_toned and AMHOF.flopped_nut_flush_draw_flop1):
            return 'BET', False

        # bot_run97_scenario3 flopped nut straight CLOSED rainbow and other flop I have some set
        # I am dominating a lot of hands, which also have nut straight, GET IT IN!
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.is_flop1_rainbow and AMHOF.flopped_what_set_flop2 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.is_flop2_rainbow and AMHOF.flopped_what_set_flop1 and AMHOF.nothing_completed_flop1):
            return 'BET', False

        # Very similar to directly below, but I have second or nut flush to go along with nut straight!
        # bot_run110 scenario1 nut straight with second nut flush draw and other board one_toned lower cards straight draw, and I have top pair
        # TODO: add top pair with 3 or more overcards; would be helpful to add here
        if (AMHOF.flopped_nut_straight_flop1 and (AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_second_nut_flush_draw_flop1) and AMHOF.flop2_one_toned_lower_cards_straight_draw and AMHOF.flop2_nums[0] in self.num_list) or \
                (AMHOF.flopped_nut_straight_flop2 and (AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2) and AMHOF.flop1_one_toned_lower_cards_straight_draw and AMHOF.flop1_nums[0] in self.num_list):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet:
                    return 'CALL', False
            else:
                # if I am IP I like a CALL, otherwise get it in
                if in_position:
                    return 'CALL', False
                else:
                    return 'BET', False

        # Was flowing through directly below this before.
        # new_bot_run16; nut straight closed one flop with higher straight redraw,
        # other flop I have top two pair on one-toned flush board where I have higher than 10 flush draw (and inside straight draw to nuts)
        # Should check raise or BET get it in
        # TODO, consider CALLING IP? and SPR
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flopped_nut_straight_with_nut_wrap_redraw_any_flop1 and
                AMHOF.flop2_one_toned and AMHOF.flopped_flush_draw_above_ten_flop2 and AMHOF.flopped_top_two_pair_flop2 and (
                        AMHOF.nut_flush_draw_suit_on_flop1 != AMHOF.nut_flush_draw_suit_on_flop2 or AMHOF.is_flop1_rainbow)) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_nut_straight_with_nut_wrap_redraw_any_flop2 and
                        AMHOF.flop1_one_toned and AMHOF.flopped_flush_draw_above_ten_flop1 and AMHOF.flopped_top_two_pair_flop1 and (
                                AMHOF.nut_flush_draw_suit_on_flop2 != AMHOF.nut_flush_draw_suit_on_flop1 or AMHOF.is_flop2_rainbow)):
            if guy_to_right_bet_size and am_i_in_position_to_bettor:
                if my_SPR_before_any_betting >= 6 and highest_spr_of_bettors_and_callers >= 6:
                    return 'CALL', False
            return 'BET', True

        # bot_run40_scenario4 nut straight one flop, two pair with top pair other board, quite dry, one-toned straight
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flop2_one_toned and AMHOF.flopped_top_two_pair_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flop1_one_toned and AMHOF.flopped_top_two_pair_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run70 scenario2 nut straight on rainbow flop with wrap redraw on
        # other flop straight completed but I have top two pair and flush draw (weak)
        # Going to combine above with new_bot_run14_scenario2;
        # Where I have same nut straight with straight redraw on rainbow but on other
        # flop I have nut straight draw on rainbow flop.
        if AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1:
            # new_bot_run_scenario14
            if AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.is_flop2_rainbow:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False
                    else:
                        return 'BET', False
            # bot_run70_scenario2
            if hand_ratings_flop2_summary.get('weak_draw') or flopped_something_weak_flop2 or AMHOF.nothing_completed_flop2:
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                else:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False
        # Same as above but switched flops around
        if AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2:
            # new_bot_run_scenario14
            if AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.is_flop1_rainbow:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if am_i_in_position_to_bettor:
                        return 'CALL', False
                    else:
                        return 'BET', False
            # bot_run70_scenario2
            if hand_ratings_flop1_summary.get('weak_draw') or flopped_something_weak_flop1 or AMHOF.nothing_completed_flop1:
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                else:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # new_bot_run23_scenario6
        # flopped closed nut straight with top two pair (three pairs in fact) A 4 2 and I have A 2 3 4 5
        # there is flush draw that I dont have
        # Other flop I have nut wrap with flush draw, two pair with top pair A Q 4 on flop and I have baby flush draw
        # I would get this in, way too strong not to
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.A2345_straight_completed_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flopped_two_pair_with_top_pair_flop1 and
                14 in AMHOF.flop2_nums and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_two_pair_with_top_pair_flop2 and (AMHOF.is_flop2_rainbow or AMHOF.flopped_any_flush_draw_flop2)) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.A2345_straight_completed_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and AMHOF.flopped_two_pair_with_top_pair_flop2 and
                14 in AMHOF.flop1_nums and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_two_pair_with_top_pair_flop1 and (AMHOF.is_flop1_rainbow or AMHOF.flopped_any_flush_draw_flop1)):
            return 'BET', True

        # new_bot_run20_scenario3
        # nut straight closed and two pair with top pair noth complete (inside straight draw too); but flops have flushes on them.
        # it is the same flush and I do not have that flush
        # It is bet (3.2 bet into 8) which I consider a bet. I would CALL in real life
        # I hit the inside straight draw, so worth adding that?
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flopped_two_pair_with_top_pair_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_two_pair_with_top_pair_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                # sticky if I am not IP, as nuts likely to change?
                return 'CALL', False

        # bot_run46_scenario3 nut straight one flop, other board straight completed I don't have it but
        # I have straight draw. See the whole scenario I would have scooped!
        # (because of backdoor hearts)
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.is_flop1_rainbow and
            AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop2 and (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2)) or \
           (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.is_flop2_rainbow and
            AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop1 and (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1)):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
        
        # bot_run47_scenario9, Same as scenario below, but this time I have monsters on both flops; prefer to go for check raise
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and \
                (hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop2_summary.get('stronger_draw')) or \
            hand_ratings_flop2_summary.get('monster_draw') and hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and \
                (hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop1_summary.get('stronger_draw')):
            return 'BET', True

        # bot_run47_scenario5, I have nut straight with nut wrap with nut flush draw one flop and anything rated or weak on other flop
        # dr17_scenario5, other board where it is weaker_draw, check that it is not COMPLETED, this is crucial, in this scenario
        # I have a feeling getting it in is the best idea. Better to get it in on turn if I still have nut straight with strong draw
        # and draw or something made on other flop?
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'):
            if any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary if rated != 'weak_draw'):
                return 'BET', True
            elif hand_ratings_flop2_summary.get('weak_draw') or flopped_something_weak_flop2:
                # IP or OOP calling? I think so
                if not guy_to_right_bet_size:
                    return 'BET', False
                # I am not folding to 3-bet my hand is too strong, I think?
                # TODO: come back to this one; don't love it tbh; changed it so I am only calling BET, there are better spots where
                # I have equity on both flops.
                if not has_it_been_three_bet:
                    return 'CALL', False
        if hand_ratings_flop2_summary.get('monster_draw') and hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'):
            if any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary if rated != 'weak_draw'):
                return 'BET', True
            elif hand_ratings_flop1_summary.get('weak_draw') or flopped_something_weak_flop1:
                # IP or OOP calling? I think so
                if not guy_to_right_bet_size:
                    return 'BET', False
                # I am not folding to 3-bet my hand is too strong, I think?
                # TODO: come back to this one; don't love it tbh; changed it so I am only calling BET, there are better spots where
                # I have equity on both flops.
                if not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run60_scenario1 nut straight (OPEN), and middle set on other flop -> GET IT IN.
        # TODO: MONITOR: If this is too aggro change it later, but I don't think it is...
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_what_set_flop2) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_what_set_flop1):
            return 'BET', True

        # Initially flows through code just below this;
        # rr1_flop scenario4 nut straight AKQJ10 rainbow one flop, other flop I have top two pair with ace and above 10 flush draw, nothing completed
        if (AMHOF.nut_straight_with_AKQJ10_rainbow_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop2 and AMHOF.flop2_nums[0] in (14, 13) and AMHOF.flopped_flush_draw_above_ten_flop2) or \
                (AMHOF.nut_straight_with_AKQJ10_rainbow_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop1 and AMHOF.flop1_nums[0] in (14, 13) and AMHOF.flopped_flush_draw_above_ten_flop1):
            # Can change it later but I think equity wise just get it in.
            # One thing I thought is if someone has set on the board where I have top two pair, but then I am blocking with 10 or higher flush draw.
            # Get it in.
            return 'BET', False
        # bot_run60_scenario6 flopped nut straight on closed straight one flop
        # other flop nothing completed, should call at least once, see if I can pick up
        # something on the turn with other flop!
        # TODO: come back, add backdoor stuff to other flop
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 =='C' and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.nothing_completed_flop1):
            if in_position:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # BLANKET: if I hit any nut straight with something strong on other board -> Check raise and get it in
        # OR CALL a bet with intention of getting it in on turn (if the flop where you have straight is draw heavy)
        # solid nut straight with something strong on other flop
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 =='C' and AMHOF.is_flop1_rainbow and any(hand_ratings_flop2_summary.get(rated) for rated in [
            'made_hand_unlikely_to_change', 'made_nuts_but_likely_to_change', 'strong_draw', 'monster_draw'])) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 =='C' and AMHOF.is_flop2_rainbow and any(hand_ratings_flop1_summary.get(rated) for rated in [
            'made_hand_unlikely_to_change', 'made_nuts_but_likely_to_change', 'strong_draw', 'monster_draw'])):
            return 'BET', True

        # not so solid nut straight with something strong on other flop
        if (AMHOF.flopped_nut_straight_flop1 and not any([AMHOF.open_or_closed_straight_flop1 =='C', AMHOF.is_flop1_rainbow]) and any(hand_ratings_flop2_summary.get(rated) for rated in [
            'made_hand_unlikely_to_change', 'made_nuts_but_likely_to_change', 'strong_draw', 'monster_draw'])) or \
            (AMHOF.flopped_nut_straight_flop2 and not any([AMHOF.open_or_closed_straight_flop2 =='C' and AMHOF.is_flop2_rainbow]) and any(hand_ratings_flop1_summary.get(rated) for rated in [
            'made_hand_unlikely_to_change', 'made_nuts_but_likely_to_change', 'strong_draw', 'monster_draw'])):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', True
            # Even if 3-bet I am still calling, with intentions of getting it in on the turn if my nut straight holds.
            return 'CALL', True

        # bot_run111 scenario1 nut straight closed one flop, other top pair with flush draw above 10
        # checked to me in position, should BET
        # if just flush draw above ten on other board? - should BET still I think
        # TODO: worth adding if I have overcards/top pair to the board, this makes a difference, especially when one board is completed!
        # TODO: yesss as per above, should add something to say I have 3 or more overs to the flop!
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flopped_flush_draw_above_ten_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_flush_draw_above_ten_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # new_bot_run22
        # I have nut straight closed on rainbow flop with two of the blockers, i.e. 4 5 3 on flop and I have 6 7 7
        # Other flop I have overpair on rainbow nothing completed board or some straight/wrap draw on rainbow nothing completed flop
        if (AMHOF.flopped_nut_straight_flop1 and any(self.num_list.count(num) >= 2 for num in AMHOF.two_card_combis_that_complete_the_straight_on_flop1[0]) and
            AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow and (AMHOF.overpair_on_flop2 or AMHOF.flopped_any_straight_draw_flop2)) or \
            (AMHOF.flopped_nut_straight_flop2 and any(self.num_list.count(num) >= 2 for num in AMHOF.two_card_combis_that_complete_the_straight_on_flop2[0]) and
             AMHOF.is_flop2_rainbow and AMHOF.is_flop1_rainbow and (AMHOF.overpair_on_flop1 or AMHOF.flopped_any_straight_draw_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    # TODO: add consideration for 3-bet? I can have stronger hands on the other board like a set or something
                    return 'CALL', False

        # new_bot_run37; full ring OOP checked to me
        # Nut straight with higher straight draw on rainbow flop1
        # Other flop 3 blockers accounted for, or can code two of the same blockers; it is closed straight with one combo of straight possible (important to code this)
        # I have two pair with top pair on the other flop; and actually two backdoor flush draws too!
        if (AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.two_same_straight_blockers_accounted_for_flop2 and
        len(AMHOF.two_card_combis_that_complete_the_straight_on_flop2) == 1 and AMHOF.flopped_two_pair_with_top_pair_flop2) or \
        (AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and AMHOF.two_same_straight_blockers_accounted_for_flop1 and
         len(AMHOF.two_card_combis_that_complete_the_straight_on_flop1) == 1 and AMHOF.flopped_two_pair_with_top_pair_flop1):
            if my_SPR_before_any_betting <= 4 or SPR_of_table_not_including_me <= 4:
                return 'BET', False
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # dr16_scenario2 I don't have A2345 straight but inside straight to nut straight, ace pair (important) and second nut flush draw
        # other flop I have top two pair on rainbow flop, nothing completed
        # full-ring I am IP, checked to me -> BET
        if (AMHOF.A2345_straight_completed_flop1 and AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.is_flop2_rainbow) or \
                (AMHOF.A2345_straight_completed_flop2 and AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.is_flop1_rainbow):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    if not has_it_been_three_bet:
                        # TODO: add SPR consideration?
                        return 'CALL', False
            # I am OOP
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                    if lowest_spr_of_bettors_and_callers >= 5 and my_SPR_before_any_betting >= 5:
                        return 'CALL', False

        # old_bot_run7 scenario2; nut straight closed one flop and a set rainbow flop.
        # Other flop I have top two pair above 10; with inside straight draw, or flush draw or backdoor flush draw
        # TODO: should top two pair need to be above 10? makes my hand stronger*
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.is_flop1_rainbow and
                AMHOF.flopped_top_two_pair_above_ten_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2)) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.open_or_closed_straight_flop2=='C' and AMHOF.is_flop2_rainbow and
                AMHOF.flopped_top_two_pair_above_ten_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1)):
            return 'BET', True

        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def straight_completed_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                     AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                     my_SPR_before_any_betting, has_it_been_three_bet,
                                     flopped_something_weak_flop1, flopped_something_weak_flop2,
                                     higest_SPR_of_other_players_in_pot, no_players_in_pot,
                                     highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                                     am_i_in_position_to_bettor, number_of_bettors_and_callers,
                                     in_position, chips_detection, my_position):

        #### N.B. First half of this function involves me having set on straight completed board, and second half doesn't

        # bot_run96_scenario6 I have bottom set baby flush draw on straight completed flop
        # And other flop I have second set on rainbow one-toned flop; code it just as nothing completed middle or bottom set.
        # I am IP in this scenario
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.flopped_what_set_flop2) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.flopped_what_set_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    # Check raising is optimal eal when I think about it
                    return True, 'BET', True
                else:
                    if not has_it_been_three_bet:
                        # Plan on turn is if board where I have middle set, nothing completed or non-obv straight completed
                        # And I still have flush draw bottom set on straight completed flop, I will BET and get it in!
                        # I am very likely good on the flop where I have middle set.
                        # Perhaps if heads up or max <= 3 players in pot do this? ; unless you think other two both have nut straight only.
                        # THen I have plenty of equity.
                        return True, 'CALL', False

        # bot_run113_scenario4 both flops straight completed, I have bottom set on one and other I have nut flush draw two pair
        # Should call at least once to BET, fold to 3-bet.
        # IN ANY POSITION I THINK CALL IS OK; if I am last to act checked to me I think betting is okay, I have good equity.
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and (
                AMHOF.flopped_any_two_pair_flop2 or AMHOF.flopped_what_set_flop2)) or \
            (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and (
                AMHOF.flopped_any_two_pair_flop1 or AMHOF.flopped_what_set_flop1)):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return True, 'CALL', False

        # dr2_scenario2 top set nut wrap on small straight completed board. 2 5 6 and I have 66789
        # Other flop I have nut wrap with some (baby in this case) flush draw
        # Defo enough to get it in
        if (AMHOF.flopped_what_set_flop1=='top' and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_nut_wrap_on_any_flop2 and (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.is_flop2_rainbow)) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_nut_wrap_on_any_flop1 and (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.is_flop1_rainbow)):
            return True, 'BET', True

        # new_bot_run3_scenario2; full ring, one flop straight completed; I have middle set and flush draw above 10
        # Other flop is dry/rainbow I have middle set but blocking top set with one of my cards;
        # (I think in my code now it treats this as top set)
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.flopped_what_set_flop2 == 'top' and
                AMHOF.flopped_flush_draw_above_ten_flop1) or \
            (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.flopped_what_set_flop1 == 'top' and
                    AMHOF.flopped_flush_draw_above_ten_flop2):
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                if am_i_in_position_to_bettor:
                    return True, 'CALL', False

        # new_bot_run5_scenario7;
        # full ring I am last to act checked to me
        # straight completed (open) and I have two blockers in my hand and there is a third one on the other flop;
        # And I have middle set on the other flop, which is one-toned flush draw.
        # The flop where straight completed; either it is rainbow, I have bare ace flush draw blocker or I have a higher straight draw
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.two_same_straight_blockers_accounted_for_flop1 and (
                AMHOF.is_flop1_rainbow or AMHOF.flopped_nut_flush_blocker_flop1 or AMHOF.flopped_any_straight_draw_straight_completed_flop1) and
            AMHOF.flopped_what_set_flop2 and AMHOF.flop2_one_toned) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.two_same_straight_blockers_accounted_for_flop2 and (
                        AMHOF.is_flop2_rainbow or AMHOF.flopped_nut_flush_blocker_flop2 or AMHOF.flopped_any_straight_draw_straight_completed_flop2) and
                 AMHOF.flopped_what_set_flop1 and AMHOF.flop1_one_toned):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        if (AMHOF.open_or_closed_straight_flop1=='O' and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_what_set_flop2=='middle' and AMHOF.flop2_nums[1] >= 10) or \
              (AMHOF.open_or_closed_straight_flop2=='O' and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flopped_what_set_flop1=='middle' and AMHOF.flop1_nums[1] >= 10):
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                if not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 9:
                        return True, 'BET', False
                # else:
                #     # It's been three-bet, hmm I think fold if I have enough behind
                #     # TODO: add some method do determine how much behind I have then fold if it is >= 2
                #     #   otherwise call.
                #     return 'FOLD', False

        # new_bot_run23_scenario1
        # top set on straight completed board, other board not completed
        # I have open-ended straight draw on other non-rainbow flop.
        # two players are least in pot and SPR >= 4.
        # let's say other flop nothing completed.
        # new_bot_run16_scenario15 added later; can consider adding separate to check raise?
        # TODO: look at the test function; if I have two backdoor flushes or a flush draw on straight completed flop then yes raise; to add.
        if (AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.is_straight_completed_on_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.is_straight_completed_on_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 4 and highest_spr_of_bettors_and_callers >= 4:
                    if no_players_to_act_ahead_of_me >= 2 or [bet for bet in chips_detection.values()].count(
                            True) >= 2:
                        return True, 'CALL', False

        # new_bot_run23_scenario3
        # middle or top set, which blocks nut closed straight other flop
        # flop where I have set either rainbow or flush draw flop and I have flush draw
        # do this IP, and SPR >= 4
        if (AMHOF.flopped_what_set_flop1 in ('top', 'middle') and AMHOF.is_straight_completed_on_flop2 and AMHOF.num_of_set_flopped_flop1 in
            AMHOF.two_card_combis_that_complete_the_straight_on_flop2[0]) or \
                (AMHOF.flopped_what_set_flop2 in ('top', 'middle') and AMHOF.is_straight_completed_on_flop1 and AMHOF.num_of_set_flopped_flop2 in
                 AMHOF.two_card_combis_that_complete_the_straight_on_flop1[0]):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # new_bot_run16_scenario10 very similar to above but I have nut flush draw (and top set in this case)
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
            if guy_to_right_bet_size:
                # defo even calling a 3-bet I have too much equity.
                return True, 'CALL', False

        # new_bot_run21 scenario1
        # Both flops rainbow.
        # one flop straight completed, I have middle set and backdoor nut flush draw (but just code middle or top set)
        # Other flop I have AKQJ10 wrap and two backdoor flushes with one nut backdoor flush, other higher than 10, but don't need to code backdoor for now
        if AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow:
            if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_what_set_flop1 in ('top', 'middle') and AMHOF.AKQJ10_wrap_flop2) or \
                    (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_what_set_flop2 in ('top', 'middle') and AMHOF.AKQJ10_wrap_flop1):
                if in_position:
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        # TODO: if it has been 3-bet and multi-way or even heads up I think I would call? Depending on SPR or even not
                        # come back when I hit this scenario in the future.
                        if not has_it_been_three_bet:
                            return True, 'CALL', False
                else:
                    # TODO: consider 3-bet if I hit this scenario in the future
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return True, 'CALL', False

        # new_bot_run20_scenario5 identical to above, but I have nut flush draw and any straight/wrap draw on other flop
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_any_straight_or_wrap_draw_flop2) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_any_straight_or_wrap_draw_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    # TODO: if it has been 3-bet and multi-way or even heads up I think I would call? Depending on SPR or even not
                    # come back when I hit this scenario in the future.
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            else:
                # TODO: consider 3-bet if I hit this scenario in the future
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return True, 'CALL', False

        # Inspo from new_bot_run16_scenario10, see above
        # But this is a catch all, where if I have some set some flush draw on straight completed flop
        # And it's checked to me in position, I should bet.
        # Let's say I have something rated on other flop too
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 and any(
                hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary if
                rated != 'weak_draw')) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 and any(
                    hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary if
                    rated != 'weak_draw')):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # new_bot_run22_scenario1
        # One flop not completed other straight completed and i have nut flush draw and bottom set on it
        # Two players are interested in the pot, SPR >= 4 for me
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 4:
                if no_players_to_act_ahead_of_me >= 2 or [bet for bet in chips_detection.values()].count(True) >= 2:
                    return True, 'CALL', False
                # old_bot_run5_scenario10; same as above but only one person ahead of me and guy on the button bet, should call, SPR is high
                # TODO: could add if set is at least middle? To make it a bit stronger? OR something rated on the other board?
                if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop1=='middle') or \
                        (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop2=='middle'):
                    return True, 'CALL', False

        # new_bot_run16_scenario13; I am IP full-ring and have top set on straight completed flop (two backdoor flush draws as well)
        # Both flops rainbow, other flop I have two pair with top pair and open-ended straight draw.
        # I should BET.
        if (AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.is_straight_completed_on_flop1 and AMHOF.is_flop2_rainbow and AMHOF.flopped_two_pair_with_top_pair_flop2 and AMHOF.flopped_any_straight_draw_flop2) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.is_straight_completed_on_flop2 and AMHOF.is_flop1_rainbow and AMHOF.flopped_two_pair_with_top_pair_flop1 and AMHOF.flopped_any_straight_draw_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False


        # bot_run119_scenario3 A2345 straight completed and is closed, and I have nut wrap on
        # other flop which is rainbow, checked to me IP -> BET
        if (AMHOF.A2345_straight_completed_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flopped_nut_wrap_on_rainbow_flop2) or \
                (AMHOF.A2345_straight_completed_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_nut_wrap_on_rainbow_flop1):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # SEMI-BLUFF last to act full ring;
        # A2345 straight complete, there is flush draw on it that I don't necessarily have, but I do have two pair with the Ace
        # Other board is one toned flush and I have ten or higher flush draw, or can say rainbow, and I have top pair
        # Crucially there is a 4 gapper between all the cards so it is dry in this sense.
        if (AMHOF.A2345_straight_completed_flop1 and AMHOF.flopped_two_pair_with_top_pair_flop1 and (
                AMHOF.is_flop2_rainbow or AMHOF.flopped_flush_draw_above_ten_flop2) and AMHOF.flop_four_gapper_between_all_nums_flop2 and AMHOF.flop2_nums[0] in self.num_list) or \
                (AMHOF.A2345_straight_completed_flop2 and AMHOF.flopped_two_pair_with_top_pair_flop2 and (
                        AMHOF.is_flop1_rainbow or AMHOF.flopped_flush_draw_above_ten_flop1) and AMHOF.flop_four_gapper_between_all_nums_flop1 and AMHOF.flop1_nums[0] in self.num_list):
            if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                return True, 'BET', False

        # rr1_flop scenario3 inside straight draw to nut straight AKQJ10 nut flush draw, other board top two pair above 10, nothing completed
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and (
                    higest_SPR_of_other_players_in_pot >= 3 or lowest_spr_of_bettors_and_callers >= 3):
                return True, 'CALL', False

        # bot_run6_recent nut flush draw one flop and top two pair noth completed other flop
        # two players have shown interest, only been BET not three-bet, SPR's are higher than 5 (it's like 20 for everyone).
        # Should call at least once, say SPR is higher than 5 in code.
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 5 and lowest_spr_of_bettors_and_callers >= 5:
                    if number_of_bettors_and_callers >= 2:
                        return True, 'CALL', False
                elif number_of_bettors_and_callers == 1:  # heads up; less value so check SPR is higher
                    if my_SPR_before_any_betting >= 13 and lowest_spr_of_bettors_and_callers >= 13:
                        if guy_to_right_bet_size and not has_it_been_three_bet:
                            return True, 'CALL', False

        # bot_run7_recent, I have nut flush draws on both flops (different suit), I have second nut straight one flop.
        # Other flop nothing is completed, and I have overpair as well.
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and (
                AMHOF.flopped_second_nut_straight_flop1 or AMHOF.flopped_second_nut_straight_flop2) and (
                    AMHOF.nothing_completed_flop1 or AMHOF.nothing_completed_flop2):
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                # Calling a 3-bet for sure if multi-way, only thing I don't love is if I bet and someone raises,
                # but equity is still too good to fold.
                return True, 'CALL', False

        # bot_run23_recent scenario4 I have second nut straight on a closed rainbow flop;
        # other flop I have AKQJ10 wrap but there is a flush draw on flop that I do not have
        # N.B. Some food for thought; I like this BET because I am in position so even if someone calls I have advantage
        # going into future streets, so make it strict that I am last to act.
        if (AMHOF.flopped_second_nut_straight_flop1 and AMHOF.is_flop1_rainbow and AMHOF.open_or_closed_straight_flop1=='C' and
            AMHOF.nut_AKQJ10_straight_non_rainbow_flop2_no_flush_redraw) or \
            (AMHOF.flopped_second_nut_straight_flop2 and AMHOF.is_flop2_rainbow and AMHOF.open_or_closed_straight_flop2=='C' and
            AMHOF.nut_AKQJ10_straight_non_rainbow_flop1_no_flush_redraw):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # new_bot_run5_scenario5; short handed I am last to act
        # One flop is dry with ace (I don't have anything on that flop)
        # Other flop is rainbow, and I have second nut straight
        # Checked to me -> BET
        if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
            if (AMHOF.is_flop1_rainbow and AMHOF.flopped_second_nut_straight_flop1 and AMHOF.flop2_nums[
                0] == 14 and AMHOF.dry_flop2) or \
                    (AMHOF.is_flop2_rainbow and AMHOF.flopped_second_nut_straight_flop2 and AMHOF.flop1_nums[
                        0] == 14 and AMHOF.dry_flop1):
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # old_bor_run6_1 third nut straight (any straight basically) with top two pair
        # other flop I have top set on straight completed flop
        # I am last to act short handed.
        if no_players_in_pot <= 3:
            if (AMHOF.flopped_what_set_flop1=='top' and AMHOF.is_straight_completed_on_flop2 and (AMHOF.flopped_top_two_pair_flop2 and (AMHOF.flopped_some_straight_flop2 or AMHOF.flopped_any_flush_draw_flop2))) or \
                (AMHOF.flopped_what_set_flop2=='top' and AMHOF.is_straight_completed_on_flop1 and (AMHOF.flopped_top_two_pair_flop1 and (AMHOF.flopped_some_straight_flop1 or AMHOF.flopped_any_flush_draw_flop1))):
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # new_bot_run16_scenario7; I have nut wrap on a straight completed flop and nut flush draw
        # And other flop I have second nut flush draw and inside straight draw nothing completed; can just code nut flush draw
        # it is checked to me IP full ring, I should for sure BET, and if raised get it in, but can code more for getting it in if deep stacked
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # SIMILAR-ish to above; old_bot_run6_1_scenario12; second nut flush draw on both flops (same one)
        # I am IP checked to me.
        # And either 7 flush suits cards accounted for OR I have straight draw on either flop or inside straight draw on both
        if (AMHOF.flopped_same_second_nut_flush_draw_on_both_flop1_and_flop2 and (
                AMHOF.seven_flush_draw_suit_account_for_flop1 or (AMHOF.flopped_nut_straight_draw_flop1 or AMHOF.flopped_nut_straight_flop2) or
            (AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_inside_straight_draw_on_flop2))):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # Semi-bluff IP;
        # new_coord_bot_run1
        # Closed straight with flush draw on one flop, which I have nothing on
        # Other flop I have top two pair with AKQJ10 wrap on rainbow flop.
        # Checked to me in position full ring -> I SHOULD BET
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.is_flush_draw_on_flop1 and AMHOF.flopped_top_two_pair_above_ten_flop2 and AMHOF.flopped_nut_wrap_on_rainbow_flop2) or \
                (AMHOF.is_straight_completed_on_flop2 and AMHOF.is_flush_draw_on_flop2 and AMHOF.flopped_top_two_pair_above_ten_flop1 and AMHOF.flopped_nut_wrap_on_rainbow_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return True, 'BET', False

        # new_bot_run14_scenario4; top set one-toned flush draw flop
        # other flop closed straight completed and 3 straight completing cards accounted for with my set.
        # but codewise I have nut flush draw.
        # BET from any position if checked to me and CALL ANY BET.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.two_straight_blockers_num_flop2) or \
              (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.two_straight_blockers_num_flop1):
            if not guy_to_right_bet_size:
                return True, 'BET', False
            else:
                # Don't really want to get it in, unless it is multi-way
                # TODO: add getting it in if it is multi-way, then my equity is huge.
                # if heads up prefer seeing next streets.
                return True, 'CALL', False

        # new_bot_run13_scenario8 nut flush draw on both flops, and second nut straight,
        # but just code both nut flush draws; as long as SPR >= 4, keep calling because you have enough equity
        # if drawing to nut flush on BOTH boards.
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop2:
            if my_SPR_before_any_betting >= 3.5:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return True, 'CALL', False

        # new_bot_run16_scenario3
        # I am IP to bettor, SPR of both us is >= 5;
        # I have top two pair with nut flush draw on straight completed flop, other flop nothing completed
        if (AMHOF.flopped_top_two_pair_on_straight_completed_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.is_straight_completed_on_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_top_two_pair_on_straight_completed_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.is_straight_completed_on_flop2 and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                if highest_spr_of_bettors_and_callers >= 5 and my_SPR_before_any_betting >= 5:
                    return True, 'CALL', False

        # old_bot_run5_scenario6; quite specific scenario
        # Pair of aces on both board one baord top two pair and othe two pair with top pair and nut flush draw on either flop
        if (AMHOF.flop1_nums[0]==14 and AMHOF.flop2_nums[0]==14 and 14 in AMHOF.num_list) and (AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_nut_flush_draw_flop2):
            if (AMHOF.flopped_top_two_pair_flop1 and AMHOF.flopped_two_pair_with_top_pair_flop2) or \
                (AMHOF.flopped_top_two_pair_flop2 and AMHOF.flopped_two_pair_with_top_pair_flop1):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return True, 'CALL', False

        # SEMI-BLUFF CALL where I am basically dead on other flop
        # But it is potentially or is already multi-way and SPR is HIGH
        # old_bot_run6_1 scenario11
        # DO NOT Change SPR >= 10; needs to be high.
        if AMHOF.flopped_what_set_flop1=='top' or AMHOF.flopped_what_set_flop2=='top':
            if my_SPR_before_any_betting >= 10:
                if no_players_to_act_ahead_of_me >= 3 or [chips_detection[pos] for pos in chips_detection if pos != my_position].count(True) >= 2:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return True, 'CALL', False


        return False, 'filler', 'filler'

    def made_nuts_one_board_something_strong_ob_play(self, guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                     my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                     in_position):
        if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
            logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
            return 'BET', False
        if in_position:
            if not guy_to_right_bet_size:
                logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                return 'BET', False
            else:
                if has_it_been_three_bet:
                    # I have nuts on one hand and something strong on other, never folding.
                    return 'CALL', False
        else:
            if not guy_to_right_bet_size:
                return 'CALL', False  # checking, OOP you do not want to BET if you have vulnerable hand, and are OOP
            else:
                if has_it_been_three_bet:
                    # I have nuts on one hand and something strong on other, never folding.
                    # get it in since I am OOP?
                    logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                    return 'BET', False


        if not guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False

    def something_made_with_weaker_draw_ob_play(self, guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot):
        """I play the same when I have something decent made one board and weaker draw on other,
        so worth having a separate function to avoid lots of duplicated code."""
        if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
            logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
            return 'BET', False
        if no_players_to_act_ahead_of_me <= 1:
            if not guy_to_right_bet_size:
                logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    return 'FOLD', False
        else:
            if not guy_to_right_bet_size:
                logging.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                return 'BET', False  # not sure about this BET but go with it for now
            else:
                if has_it_been_three_bet:
                    return 'FOLD', False  # there are better spots
                else:
                    return 'CALL', False

    def check_to_faint_weakness_with_nuts(self, AMHOF, in_position, guy_to_right_bet_size, no_players_in_pot,
                                          am_i_in_position_to_bettor):
        """Covers cases where I have made nuts on one flop, and something super strong on other
        and I want to faint some weakness rather than betting, so I get more money or free roll on turn or river

        N.B. Couple OF THINGS TO CHECK WHEN DECISION WHETHER TO FAINT WEAKNESS OR NOT:
        1) are the a few players left to act
        2) Can I hit the nuts on the other board, OR can other board nuts change
        3) Perhaps a third is whether pot is big enough already!
        4) is other board completed and shareable, in particular straight or paired; if so multiple players may come along!
        """

        # inspo old_bot_run_7_scenario6;
        # overhouse one flop, other flop top set; I am IP checked to me, I should check too to faint weakness
        # Betting doesn't achieve much
        if (AMHOF.flopped_overhouse_on_flop1 and AMHOF.flopped_what_set_flop2=='top') or \
              (AMHOF.flopped_overhouse_on_flop2 and AMHOF.flopped_what_set_flop1 =='top'):
            if in_position and not guy_to_right_bet_size and no_players_in_pot > 2:
                print('my hand is too strong, checking to faint weakness')
                logging.info('my hand is too strong, checking to faint weakness')
                return 'CALL', False

        # old_bot_run6_1_scenario4
        # Top set and nut flush on one flop, other flop nothing completed (I have top two pair with some flush draw)
        # There are 4 players ahead of me in this case, but even if less I don't mind it getting on the turn and someone betting earlier on hopefully
        if (AMHOF.flopped_what_set_flop1=='top' and AMHOF.flopped_nut_flush_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_what_set_flop2=='top' and AMHOF.flopped_nut_flush_flop2 and AMHOF.nothing_completed_flop1):
            if not guy_to_right_bet_size:
                print('my hand is too strong, checking to faint weakness')
                logging.info('my hand is too strong, checking to faint weakness')
                return 'CALL', False

        # new_bot_run30_scenario8
        # Quads one flop and other flush completed,
        # I am IP to bettor - should call rather than raise, let board pair
        if (AMHOF.flopped_quads_flop1 and AMHOF.is_flush_completed_on_flop2 and not AMHOF.flopped_what_set_flop2) or \
            (AMHOF.flopped_quads_flop2 and AMHOF.is_flush_completed_on_flop1 and not AMHOF.flopped_what_set_flop1):
            if am_i_in_position_to_bettor and guy_to_right_bet_size:
                print('my hand is too strong, calling a bet to faint weakness')
                logging.info('my hand is too strong, calling a bet to faint weakness')
                return 'CALL', False

        # new_bot_run30_scenario9
        # Quads one flop and house with overhouse other flop
        if (AMHOF.flopped_quads_flop1 and AMHOF.flopped_house_with_overhouse_avail_flop2) or \
            (AMHOF.flopped_quads_flop2 and AMHOF.flopped_house_with_overhouse_avail_flop1):
            print('my hand is too strong, calling a bet to faint weakness')
            logging.info('my hand is too strong, calling a bet to faint weakness')
            return 'CALL', False

        # new_bot_run41_scenario4; nut flush one flop and middle set (10's) on other nothing completed
        # 4 players ahead of me; but should faint weakness no matter how many players, BET on turn and then on river if my flush is in tact
        if (AMHOF.flopped_nut_flush_flop1 and AMHOF.flopped_what_set_flop2 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_flop2 and AMHOF.flopped_what_set_flop1 and AMHOF.nothing_completed_flop1):
            print('my hand is too strong, checking to faint weakness')
            logging.info('my hand is too strong, checking to faint weakness')
            return 'CALL', False

        return 'BET', True

    def did_short_stack_bet(self, SPR_of_table_not_including_me, my_SPR_before_any_betting, chips_detection, my_position):
        """
        Inspo: old_bot_run6_2 scenario3; guy with SPR 2.01 bet. My spr is 9.01

        N.B. importantly it should be first person who bets that is short stack.
        Way to figure this is to collect pos of all the bettors/callers and look at the one with the lowest POSITION numerically.
        """
        min_pos_of_bettors_and_callers = min([opp for opp in chips_detection if chips_detection[opp]])
        if min_pos_of_bettors_and_callers == my_position:
            # I could have been the first one to bet! and someone raised behind me, then we are here
            # new_bot_run30_scenario7
            return False
        if SPR_of_table_not_including_me.get(min_pos_of_bettors_and_callers) <= 2.5:
            if my_SPR_before_any_betting >= 8.5:
                return True
        return False

    def analyse_action_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                               my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                               SPR_of_table_not_including_me, my_position, chips_detection, no_players_in_pot,
                               pot_size, am_i_in_position_to_bettor, ):
        short_stack_bet = False
        if guy_to_right_bet_size:
            short_stack_bet = self.did_short_stack_bet(SPR_of_table_not_including_me, my_SPR_before_any_betting,
                                                       chips_detection, my_position)

        # These are just to say that I have literally anything on one flop of the flops, which could turn
        # into something decent on turn; it is to help situation where I have monster on other board.
        # But if I have literally nothing on one flop, then even monster but non-nutted on other board worth folding
        # Includes: any_two_pair, any_flush_draw, any_set_on_any_board, any_straight_or_wrap_draw
        # TODO: add top pair above ten and other two cards low cards and I have two other cards higher than 10
        #   add it to this or to weaker_draw?
        flopped_something_weak_flop1 = any([AMHOF.flopped_any_two_pair_flop1, AMHOF.flopped_any_flush_draw_flop1,
                                            AMHOF.flopped_what_set_flop1, AMHOF.flopped_any_straight_or_wrap_draw_flop1,
                                            AMHOF.flopped_pair_of_aces_one_toned_or_dry_flop1])
        flopped_something_weak_flop2 = any([AMHOF.flopped_any_two_pair_flop2, AMHOF.flopped_any_flush_draw_flop2,
                                            AMHOF.flopped_what_set_flop2, AMHOF.flopped_any_straight_or_wrap_draw_flop2,
                                            AMHOF.flopped_pair_of_aces_one_toned_or_dry_flop2])

        flopped_something_strong_flop1 = any(hand_ratings_flop1_summary.get(key) for key in [
                'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])
        flopped_something_strong_flop2 = any(hand_ratings_flop2_summary.get(key) for key in [
                'made_hand_unlikely_to_change', 'made_hand_but_pot_dominated', 'strong_draw', 'monster_draw'])

        # highest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
        # As opp's SPR could be < 1, not just my SPR.
        lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers = None, None
        pos_of_bettors_and_callers = [opp for opp in chips_detection if chips_detection[opp] if opp != my_position]
        highest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
        lowest_SPR_of_other_players_in_pot = min([val for val in SPR_of_table_not_including_me.values() if val != 0])
        number_of_bettors_and_callers = len(pos_of_bettors_and_callers)
        if guy_to_right_bet_size:
            lowest_spr_of_bettors_and_callers = min(
                SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp!=my_position and chips_detection[opp])
            highest_spr_of_bettors_and_callers = max(
                SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp!=my_position and chips_detection[opp])

        # Danger_zone_spr;
        # This is to help with cases where I DO NOT have nutted hand and my hand is potentially dominated
        # So if SPR is in the 'danger zone', i.e. I have enough back to make the FOLD worthwhile to save money,
        # if it is 3-bet.
        # I used this to decide if I should BET as first_bettor, and to FOLD to 3-bets after I have bet!
        # RULE: danger_zone_spr is if my SPR or highest SPR of those in pot is between 1.5 to 4.
        # use this in combination of detect_real_3_bet to fold to raises after I have bet**
        # It isn't really for first_bettor; more for the latter.
        # ONLY THING I WAS FEARFUL OF:
        # That (I think) is considered is if I bet and someone raises all in
        # then I fold, but I have 3-bet detection that will just consider that a bet if the raise is not big enough!
        danger_zone_spr = True if (4 <= my_SPR_before_any_betting > 1.5) or (4 >= highest_SPR_of_other_players_in_pot > 1.5) else False

        in_position = True if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0) else False

        # TODO: If my SPR is <= 1 on the flop, if I hit anything except for weak draw on either hand
        # and SPR <= 1, I should auto go all in on flop for sure.
        # N.B. just to note that if it is multi-way it can easily be SPR <= 1, but I think still
        # my hand rating is my hand rating regardless of however many in the pot.
        # bot_run22 scenario2 top two pair above 10 no flush draw and non-nut straight + nut flush draw ob
        if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
            if any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary if rated != 'weak_draw') or \
                    any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary if rated != 'weak_draw'):
                logging.info(f'my_SPR_before_any_betting or highest_SPR_of_other_players_in_pot is less than 1 and I have something'
                            f'rated, so going all in regardless ')
                print(f'my_SPR_before_any_betting or highest_SPR_of_other_players_in_pot is less than 1 and I have something'
                            f'rated, so going all in regardless ')
                return 'BET', False

        # absolute nuts
        # N.B. Second argument returned is whether to check-raise
        if hand_ratings_flop1_summary.get('made_hand_wont_change') or hand_ratings_flop2_summary.get('made_hand_wont_change'):
            # Special case where my hand is too strong, better to check to faint weakness for more action on turn/river
            # inspo old_bot_run_7_scenario6;
            return self.check_to_faint_weakness_with_nuts(AMHOF, in_position, guy_to_right_bet_size, no_players_in_pot,
                                                          am_i_in_position_to_bettor)

        # N.B. I checked made_nuts_but_likely_to_change are strong hands and happy to get them in
        # made_nuts_but_likely_to_change + made_nuts_but_likely_to_change
        if hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change') and hand_ratings_flop2_summary.get(
                'made_nuts_but_likely_to_change'):
            return 'BET', True


        # TODO: add all scenario where you would get it in; 4-5 SPR is still high, e.g. in a pot size of 10 your stack is 40-50
        #   so make sure these are strong hands
        # LOWER SPR btw myself and others in pot, if <= 4.5 on flop, certain hands I would like to BET and get it in
        # it is going in anyway on the turn if you BET, or call a BET
        if my_SPR_before_any_betting <= 4.5 or highest_SPR_of_other_players_in_pot <= 4.5:
            low_spr_strat_met, action_on_flop, check_raise = self.low_spr_strat_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                                        AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                        my_SPR_before_any_betting, extra_information,
                                                                                        flopped_something_weak_flop1, flopped_something_weak_flop2,
                                                                                        has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                                                                        highest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                                                                                        chips_detection, my_position, SPR_of_table_not_including_me,
                                                                                        highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                                                                                        in_position)
            if low_spr_strat_met:
                return action_on_flop, check_raise

        # Don't change the below order of function for complete boards; the more 'complete' stuff should come first.
        # Because it definitely matters more in some sense.
        if AMHOF.is_board_paired_on_flop1 or AMHOF.is_board_paired_on_flop2:
            return self.board_paired_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                             my_SPR_before_any_betting, extra_information,
                                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                                             has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                             highest_SPR_of_other_players_in_pot, lowest_SPR_of_other_players_in_pot,
                                             chips_detection, my_position, SPR_of_table_not_including_me,
                                             highest_spr_of_bettors_and_callers, lowest_spr_of_bettors_and_callers,
                                             in_position, pos_of_bettors_and_callers, flopped_something_strong_flop1,
                                             flopped_something_strong_flop2)

        if AMHOF.is_flush_completed_on_flop1 or AMHOF.is_flush_completed_on_flop2:
            return self.flush_completed_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                danger_zone_spr, no_players_in_pot, highest_SPR_of_other_players_in_pot,
                                                lowest_SPR_of_other_players_in_pot, in_position, am_i_in_position_to_bettor,
                                                chips_detection, my_position)

        if AMHOF.flopped_nut_straight_flop1 or AMHOF.flopped_nut_straight_flop2:
            return self.flopped_nut_straight_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                     AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                     my_SPR_before_any_betting, has_it_been_three_bet,
                                                     flopped_something_weak_flop1, flopped_something_weak_flop2,
                                                     highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                     am_i_in_position_to_bettor, highest_spr_of_bettors_and_callers,
                                                     in_position, lowest_spr_of_bettors_and_callers,
                                                     SPR_of_table_not_including_me)

        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return self.flopped_top_set_no_made_straight_or_flush(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                  my_SPR_before_any_betting, has_it_been_three_bet,
                                                                  highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                                  chips_detection, am_i_in_position_to_bettor,
                                                                  lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers,
                                                                  in_position)

        if AMHOF.is_straight_completed_on_flop1 or AMHOF.is_straight_completed_on_flop2:
            straight_complete_strat_met, action_on_flop, check_raise = self.straight_completed_on_flop(
                                                   hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                   AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                   my_SPR_before_any_betting, has_it_been_three_bet,
                                                   flopped_something_weak_flop1, flopped_something_weak_flop2,
                                                   highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                   highest_spr_of_bettors_and_callers,
                                                   lowest_spr_of_bettors_and_callers,
                                                   am_i_in_position_to_bettor, number_of_bettors_and_callers,
                                                   in_position, chips_detection, my_position)
            if straight_complete_strat_met:
                return action_on_flop, check_raise



        ######### FIRST FEW SCENARIOS WERE IN A SEPARATE flopped_nut_flush_draw_some_set_function but removed function as it is unecessary#######
        # top set nut flush draw + something rated ob
        # late_December_2024 scenario1_for_reference_only TOP SET WITH NUT FLUSH DRAW (str8 not completed) + anything rated on other board -> BET
        if (AMHOF.flopped_top_set_nut_flush_draw_flop1 and (any(hand_ratings_flop2_summary[rated] for rated in
                                                                hand_ratings_flop2_summary) or AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2)) or \
                (AMHOF.flopped_top_set_nut_flush_draw_flop2 and (any(hand_ratings_flop1_summary[rated] for rated in
                                                                     hand_ratings_flop1_summary) or AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2)):
            return 'BET', True

        # Top set nut flush draw - NOW RATED AS made_hand_unlikely_to_change**
        # good chance I will hit absolute non-shared nuts on turn
        # below is a blanket to make sure we play it
        if AMHOF.flopped_top_set_nut_flush_draw_flop1 or AMHOF.flopped_top_set_nut_flush_draw_flop2:
            if not guy_to_right_bet_size:
                # I can still be outdraws depending on other flop; I prefer hitting something before betting if other flop
                # strength is unknown, unless I am IP and checked to me then it is okay
                if in_position:
                    return 'BET', False
            else:
                # regardless of other board, I think I would call this if it hasn't been 3-bet
                if not has_it_been_three_bet:
                    return 'CALL', False
                if my_SPR_before_any_betting <= 1.5 or highest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                # TODO: add if i have some backdoors? Then worth continuing I reckon, otherwise top of this funciton will cover
                # if has_it_been_three_bet:
                #     # only get it in if you have something on other board, else FOLD if your SPR is anything > 1.5
                #     if (AMHOF.flopped_top_set_nut_flush_draw_flop1 and flopped_something_weak_flop2) or \
                #             (AMHOF.flopped_top_set_nut_flush_draw_flop2 and flopped_something_weak_flop1):
                #         return 'CALL', False

        # dr1_flop_scenario5 middle set nut flush draw one flop (open-ended straight draw too acc), nothing on other flop;
        # Should call if BET but fold to 3-bet for sure. Esp if it is full-ring. Short-handed can be more aggro/looser.
        # I reckon I even fold, unless there are more than one callers OR I have straight draw
        # so middle set is meaningless? I think so, full-ring
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 == 'middle':
            if no_players_in_pot <= 3 and am_i_in_position_to_bettor:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
            # full ring here potentially
            if AMHOF.flopped_any_straight_or_wrap_draw_flop1:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
                if not guy_to_right_bet_size and no_players_to_act_ahead_of_me <= 1:
                    return 'BET', False
        if AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 == 'middle':
            if no_players_in_pot <= 3 and am_i_in_position_to_bettor:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
                if not guy_to_right_bet_size and no_players_to_act_ahead_of_me <= 1:
                    return 'BET', False
            # full ring here potentially
            if AMHOF.flopped_any_straight_or_wrap_draw_flop2:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run20_scenario3 nut flush draw bottom set on one flop, other flop I have top two pair (AK), but coding wise say top two pair with A.
        # nothing completed on either flops, and I am IP to bettor. Our SPR's are high, like 15+ high, but codewise say 7
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop1 and AMHOF.top_two_pair_with_ace_or_king_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop2 and AMHOF.top_two_pair_with_ace_or_king_flop1):
            if my_SPR_before_any_betting >= 7 and am_i_in_position_to_bettor:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size and my_SPR_before_any_betting >= 7:
                        return 'BET', False



        ###############################
        # BELOW are all scenarios where NOTHING IS COMPLETED ON BOTH flops
        # N.B. since I don't have top set (or it would be covered above) - should NEVER BE GETTING IT IN. CALLING AT MOST.
        ###############################
        """
        (R)!!! 
        KEEP IN MIND THE RULE ABOUT BETTING DRAWS OOP:
        Should be ONLY BE BETTING strong ones, and ONLY IN POSITION. 
        Continue aggression on turn if you miss but board completes, SPR permitting
        """
        # made_hand_unlikely_to_change + anything (except weak_draw, then call a BET or BET if checked to me)-> BET GET IT IN.
        if hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change'),
                                                                                   hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),  # consider removing?
                                                                                   hand_ratings_flop2_summary.get('strong_draw'),
                                                                                   hand_ratings_flop2_summary.get('monster_draw')]):
            return 'BET', True
        if hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change'),
                                                                                   hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),  # consider removing?
                                                                                   hand_ratings_flop1_summary.get('strong_draw'),
                                                                                   hand_ratings_flop1_summary.get('monster_draw')]):
            return 'BET', True
        if (hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop2_summary.get('weak_draw')) or \
                (hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop1_summary.get('weak_draw')):
            # I changed it to bet in any position after late_December_2024 'scenario6_nut_straight_closed_and_nut_wrap_plus_flush_draw_ob.mov'
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # Would want to check other flop that is decent enough to get it in in the event someone does 3-bet and go crazy
                    # if you look at what I rate as made_hand_unlikely_to_change, I would get it in even if facing a 3-bet
                    return 'CALL', False

        # made_nuts_but_likely_to_change + something strong (or weaker draw)
        if hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change') and \
                any([hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),  # consider removing
                     hand_ratings_flop2_summary.get('strong_draw'),
                     hand_ratings_flop2_summary.get('monster_draw')]):
            self.made_nuts_one_board_something_strong_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                              my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                              in_position)
            # weak_draw other flop, consider separately as I wouldn't play as aggro as above, and would fold.
            if hand_ratings_flop2_summary.get('weak_draw'):
                self.something_made_with_weaker_draw_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                             my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot)
        if hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change') and \
                any([hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),  # consider removing
                     hand_ratings_flop1_summary.get('strong_draw'),
                     hand_ratings_flop1_summary.get('monster_draw')]):
            self.made_nuts_one_board_something_strong_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                              my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot, no_players_in_pot,
                                                              in_position)
            # weak_draw other flop, consider separately as I wouldn't play as aggro as above, and would fold.
            if hand_ratings_flop1_summary.get('weak_draw'):
                self.something_made_with_weaker_draw_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                             my_SPR_before_any_betting,highest_SPR_of_other_players_in_pot)

        ###############
        # Below covers combinations of 1) monster_draw 2) strong_draw 3) made_hand_but_pot_dominated 4) weak_draw
        ################

        # monster_draw + monster_draw
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop2_summary.get('monster_draw'):
            if my_SPR_before_any_betting <= 1.5 or highest_SPR_of_other_players_in_pot <= 1.5:
                # SPR very shallow, just get it in, my equity is more than enough
                return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:  # betting here since I need to make the most of position, I can rep more hands if I bet earlier!
                    return 'BET', False
                else:
                    return 'CALL', False  # ready to go all in, too much equity to fold.
            else:
                # I am OOP facing a BET
                if guy_to_right_bet_size:
                    # ready to go all in, too much equity to fold.
                    return 'CALL', False

        # Special case, middle set one board, and open-ended straight draw + flush draw other flop
        # Top num is on both flops (so code treats middle set as top set)
        # bot_run23_flop_scenario1
        # TODO: consider splitting out weaker draw?
        if AMHOF.flopped_middle_set_top_card_on_both_flops1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]) or \
            AMHOF.flopped_middle_set_top_card_on_both_flops2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary]):
            # Cant consider 3-bets later? if I find I am dominated by someone who has the unlikely top set; I think just a cooler
            # Because just the same someone could have top two pair or something,which I am dominating
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            # Hand is strong, but better take free card OOP.

        # DO NOT MOVE LOWER
        # new_bot_run30_scenario10;
        # Top two pair on both flops and AKQJ10 wrap on both flops;
        # at least one flop rainbow, nothing completed on either flops
        if (AMHOF.flopped_top_two_pair_flop1 and AMHOF.AKQJ10_wrap_flop1 and AMHOF.nothing_completed_flop1 and AMHOF.nothing_completed_flop2 and
            AMHOF.AKQJ10_wrap_flop2 and AMHOF.flopped_top_two_pair_flop2) and (AMHOF.is_flop1_rainbow or AMHOF.is_flop2_rainbow):
            return 'BET', False

        # monster_draw + strong_draw / monster_draw / strong_draw + strong_draw
        if (hand_ratings_flop1_summary.get('monster_draw') and (hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'))) or\
                (hand_ratings_flop2_summary.get('monster_draw') and (hand_ratings_flop1_summary.get('strong_draw') or hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'))):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if has_it_been_three_bet:
                        if my_SPR_before_any_betting >= 9 or highest_SPR_of_other_players_in_pot >= 9:
                            # See dec_X10_scenario1.5 scenario1_5_nut_wrap_rainbow_board_top_two_pairs_ob
                            # hand too strong to fold, SPR was lower than 9
                            # Another scenario - bot_run38_scenario5
                            return 'CALL', False
                    else:
                        # bot_run13 - scenario9_5_nut_wrap_both_flops_and_flush_draw_if_flush_draw_avail
                        return 'CALL', False  # calling just a bet
            else:
                # I am OOP
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        # If three-bet only continue if strong draws, and not made_hand_but_pot_dominated as I could be dead
                        if (hand_ratings_flop1_summary.get('monster_draw') and (hand_ratings_flop2_summary.get('strong_draw'))) or \
                                (hand_ratings_flop1_summary.get('strong_draw') and (hand_ratings_flop2_summary.get('monster_draw'))):
                            if my_SPR_before_any_betting >= 5 or highest_SPR_of_other_players_in_pot >= 5:
                                # SPR guarantees good equity for at least next street, i.e. SPR will be >= 1 on turn;
                                # if it has not been three bet, which is the case here
                                return 'CALL', False

        # bot_run47_scenario1, monster draw one flop, other flop open-ended straight with two over pairs on non-rainbow
        # flop I don't have flush draw
        if (hand_ratings_flop1_summary.get(
                'monster_draw') and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flopped_two_overpairs_on_flop2) or \
                (hand_ratings_flop2_summary.get(
                    'monster_draw') and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_two_overpairs_on_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', True
                else:
                    # Equity wise I'm doing okay even if it goes in, not ideal but okay
                    return 'CALL', False
            # Better to take a free card if I am OOP

        # old_bot_run6_1_scenario12; second nut flush draw on both flops (same one)
        # I am IP checked to me.
        # And either 7 flush suits cards accounted for OR I have straight draw on either flop or inside straight draw on both
        if (AMHOF.flopped_same_second_nut_flush_draw_on_both_flop1_and_flop2 and (
                AMHOF.seven_flush_draw_suit_account_for_flop1 or (
                AMHOF.flopped_nut_straight_draw_flop1 or AMHOF.flopped_nut_straight_flop2) or
                (AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_inside_straight_draw_on_flop2))):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run5_scenario4 similar to above
        # We are 3-ways (short-handed), I have AKQJ10 wrap with Q high (above 10) flush draw
        # Other flop is one-toned flush draw and I have top pair above 10
        # Checked to me and I am last to act -> BET
        if (AMHOF.AKQJ10_wrap_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1 and AMHOF.flop2_one_toned and AMHOF.is_flush_draw_on_flop2 and AMHOF.flop2_nums[0] in self.num_list) or \
                (AMHOF.AKQJ10_wrap_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2 and AMHOF.flop1_one_toned and AMHOF.is_flush_draw_on_flop1 and AMHOF.flop1_nums[0] in self.num_list):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # monster_draw + low_SPR
        # dec_X10_scenario1.5 scenario1_5_nut_wrap_rainbow_board_top_two_pairs_ob
        # bot_run7 scenario3_nut_flush_draw_some_wrap_noth_completed_ob
        # late_December_2024 Scenario4; scenario4_monster_draw_nothing_ob_someone_bet_flop_SPR_4_above_call
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.nothing_completed_flop2) or \
                (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
                # SPR too shallow to do anything else
                return 'BET', False
            # TODO: check that other board I have baackdoor or something, otherwise all I am playing is a draw on one board, which is not what we want to continue with
            # Don't want to play draws even if strong too aggressively, take free card and set up the turn with two draws,
            # by playing passively it also disguises the strength of your hand when you hit on turn.
            # if my_SPR_before_any_betting >= 4 and highest_SPR_of_other_players_in_pot >= 4:
            #     if guy_to_right_bet_size and not has_it_been_three_bet:
            #         # I think fold to 3-bet if I have nothing on other flop, there are much better situations
            #         return 'CALL', False

        # monster + anything weak other flop, I am in position and it has been bet; fold to a 3-bet
        # bot_run47_scenario3
        if (hand_ratings_flop2_summary.get('monster_draw') and flopped_something_weak_flop1) or \
                (hand_ratings_flop1_summary.get('monster_draw') and flopped_something_weak_flop2):
            # If I am OOP, there are better spots, while monster_draw is strong, I don't have much on other flop
            # and am inviting trouble, especially OOP.
            # TODO: consider adding case where there was a bettor and multiple callers - then I have equity to call!
            #    exactly like I later added old_bot_run_6_1_scenario8_1;
            #    nut flush draw with inside straight draw to nuts, and other flop nut straight draw on non-rainbow flop.
            #    it's monster because nut flush draw any set, consider removing this from the rating?? As it's dominated*
            if in_position:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # From bot review 4, where the SPR of opponents are 1.5 or less.
        # Nut or second nut flush draw on both boards - equity too high and SPR too low to do anything but get it in.
        if (AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_second_nut_flush_draw_flop1) and \
                (AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2):
            # TODO: add if I have any straight/wrap draws, then my hand is SUPER strong.
            # This is not that strong, if SPR is low then fine, but otherwise don't do anything but check, DO NOT CALL
            # because if I am drawing to second nut flush draw only this is WEAK.
            if highest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                return 'BET', True
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SPECIAL CASE - same nut flush draw on both boards;
        # bot_run7 scenario1_nut_flush_both_boards_nut_wrap_one_and_top_pair_ob
        # TODO: add if I have anything else with it like straight or wrap draw, then I have enough
        # equity to go in no matter what
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and \
                AMHOF.nut_flush_draw_suit_on_flop1 == AMHOF.nut_flush_draw_suit_on_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # late_December_2024 video Scenario1; top two with ace on both boards; both boards one-toned - checked
        # TODO: Consider change below such that the top card is on both flops and in my hand, then can be more aggro.
        if AMHOF.flopped_top_two_pair_flop1 and AMHOF.flopped_top_two_pair_flop2:
            if AMHOF.flop1_one_toned and AMHOF.flop2_one_toned:
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if am_i_in_position_to_bettor or no_players_to_act_ahead_of_me == 0:
                            if guy_to_right_bet_size and not has_it_been_three_bet:
                                return 'CALL', False
            # A set crushes me, so better BET in position only

        # bot_run13 - scenario6_top_two_pair_dry_board_with_top_pair_ace_ob_one_toned_straight
        if (AMHOF.dry_flop1 or AMHOF.flop1_one_toned) and (AMHOF.dry_flop2 or AMHOF.flop2_one_toned):
            # Top two pair one flop and other flop pair of ace
            # Or top two pair with an ace and any two pair ob
            if ((AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_top_two_pair_flop2) and
                ((14 in AMHOF.flop1_nums and 14 in self.num_list) or (14 in AMHOF.flop2_nums and 14 in self.num_list))) or \
            (((AMHOF.flopped_top_two_pair_flop1 and 14 in AMHOF.flop1_nums) and AMHOF.flopped_any_two_pair_flop2) or
                    (AMHOF.flopped_top_two_pair_flop2 and 14 in AMHOF.flop2_nums and AMHOF.flopped_any_two_pair_flop1)):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet and am_i_in_position_to_bettor:
                            return 'CALL', False
                    # Not worth calling bet I think - my hands are super vulnerable; crushed by sets for example,
                    # This is a one and done type deal. And so being in position is of utmost importance.
                    # May be worth one call in position.
                # Like above, set has me in terrible shape so only BET in position checked

        # dr3_scenario3 top two pair dry flop with ace, other flop top two pair on draw heavy flop
        # I have nut flush backdoor or wrap backdoor, SPR myself and opp >= 13, should call a BET
        # Defo fold at any raises
        # (Extra to the above, if short handed and I am IP, and checked to me -> BET)
        if (AMHOF.top_two_pair_with_ace_or_king_flop1 and AMHOF.flopped_top_two_pair_flop2 and (AMHOF.flopped_backdoor_wrap_on_flop2 or AMHOF.flopped_backdoor_nut_flush_draw_flop2)) or \
                (AMHOF.top_two_pair_with_ace_or_king_flop2 and AMHOF.flopped_top_two_pair_flop1 and (AMHOF.flopped_backdoor_wrap_on_flop1 or AMHOF.flopped_backdoor_nut_flush_draw_flop1)):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 13 and lowest_spr_of_bettors_and_callers >= 13:
                    return 'CALL', False
            #TODO: consider takin free card below - it is short handed though so I don't hate the bet
            if not guy_to_right_bet_size:
                if in_position:
                    return 'BET', False

        # bot_run7 scenario4_middle_set_straight_made_have_something_weak_ob
        # bot_run12_flop - scenario3_top_set_on_straight_made_board_SPR_greater_than_four_last_to_act_facing_bet - checked
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.is_flush_draw_on_flop1 and AMHOF.flopped_what_set_flop1 in ('top', 'middle') and
            (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2 or any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary))) or \
           (AMHOF.is_straight_completed_on_flop2 and AMHOF.is_flush_draw_on_flop2 and AMHOF.flopped_what_set_flop2 in ('top', 'middle') and
            (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1 or any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary))):
            if in_position:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 9 and highest_SPR_of_other_players_in_pot >= 9:  # see comments of test why SPR of 9.
                        return 'CALL', False
                else:
                    if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:  # don't change this
                        if (highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1):
                            # semi-bluffing, FOLD to any raise.
                            return 'BET', False

        # bot_run46 scenario4 nut flush door backdoor wrap one flop, other flop something rated, only continue in position to bettor
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_backdoor_wrap_on_flop1 and any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary)) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_backdoor_wrap_on_flop2 and any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary)):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                return 'CALL', False
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run23_scenario4 nut straight one board nothing completed other and I don't have much
        # This is a semi-bluff, fold to any resistance
        if hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') or hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run35_scenario2 nut wrap on rainbow flop and top pair on dry flop
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.flopped_top_pair_on_dry_flop2) or \
            (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.flopped_top_pair_on_dry_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # If OOP better to take a free card and BET on turn when you hit! 
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 3 and highest_SPR_of_other_players_in_pot >= 3:
                        return 'CALL', False

        # bot_run35_scenario3 nut flush draw one flop other flop not completed at least one called to bet, high SPR
        # old_bot_run6_1 scenario8_2
        # TODO: from old bot run scenario, consider adding more to below than just nut flush draw; not sure by itself if it is enough but can leave it for now
        #   can't be too terrible
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting >= 9 and highest_SPR_of_other_players_in_pot >= 9:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # At least one caller to the BET apart from me
                    if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                        return 'CALL', False

        # bot_run63_scenario4 similar to above but someone bet, it is my turn to act and lots of players behind me who checked or are yet to act
        # IDENTICAL TO THE ABOVE bot_run35, but here I also have top two pair, and so I am lowering threshold of SPR to >= 4,
        # since I have more outs!
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting >= 4 and highest_SPR_of_other_players_in_pot >= 4:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # At least one caller to the BET apart from me
                    if sum(chips_detection[opp] for opp in chips_detection if opp != my_position) >= 2:
                        return 'CALl', False

        # bot_run41_scenario4 AK top two pair with nut flush draw, I am OOP, but highest SPR <= 5, other flop nothing completed
        if my_SPR_before_any_betting <= 4 or highest_SPR_of_other_players_in_pot <= 4:
            if (AMHOF.flopped_nut_flush_draw_flop1 and (AMHOF.flopped_top_two_pair_AK_flop1 or AMHOF.flopped_top_two_pair_AQ_flop1) and
                    AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and (AMHOF.flopped_top_two_pair_AK_flop2 or AMHOF.flopped_top_two_pair_AQ_flop2) and
                 AMHOF.nothing_completed_flop1):
                # Still prefer only betting in position
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
        
        # bot_run42_scenario8 I have set on one board and this set card
        # is one of the straight completing card on the other flop which is a CLOSED straight.
        # This is a SEMI-bluff.
        if AMHOF.flopped_set_flop1_completing_closed_straight_flop2 or AMHOF.flopped_set_flop2_completing_closed_straight_flop1:
            if ((highest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (highest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run42_scenario13_nut_flush_draw different suit on flops with an overpair of aces
        # bot_run7_recent_scenario2 exactly the same scenario.
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1 and AMHOF.nothing_completed_flop2:
            if self.num_list.count(14) == 2:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # I have 44% equity on both flops if I assume that my aces are good if I hit a set.
                    # SO even if 3-bet I would call.
                    return 'CALL', False

        # bot_run47_scenario2 AKQJ10 nut wrap with second nut flush draw + something rated other flop
        # should bet in any position if not bet, and call BET or even 3-bet, but call any resistance don't get it in
        # TODO: split out below so that if other board it is something strong, then go with it.
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_second_nut_flush_draw_flop1 and any(
                hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary)) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_second_nut_flush_draw_flop2 and any(
                    hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop1_summary)):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # TODO: add that if other board rated 'weak' then FOLD, not strong enough for sure
                        return 'CALL', False
            else:
                # I am OOP
                # Equity wise it is not super super good, depending on what the other board rating is
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 10 and highest_SPR_of_other_players_in_pot >= 10:
                        return 'CALL', False
        
        # bot_run42_scenario5 nut wrap draw with backdoor nut flush draw one flop, other flop anything
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_backdoor_nut_flush_draw_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_backdoor_nut_flush_draw_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 10 and highest_SPR_of_other_players_in_pot >= 10:
                    return 'CALL', False

        # bot_run46 nut wrap any flop one flop, top two pair (or set) with nut_straight draw and flush draw
        # TODO: looks okay for now even betting OOP, but come back if not
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and (AMHOF.flopped_top_two_pair_flop2 or AMHOF.flopped_what_set_flop2) and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flopped_any_flush_draw_flop2) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and (AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_what_set_flop1) and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_any_flush_draw_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
            if not guy_to_right_bet_size:
                return 'BET', False

        # bot_run91 scenario1 nut wrap on both flops one rainbow other flush draw where I have baby flush draw
        # I am OOP with full ring table
        if (AMHOF.flopped_nut_wrap_on_rainbow_flop1 and (AMHOF.flopped_nut_wrap_on_rainbow_flop2 or (
                AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_any_flush_draw_flop2))) or \
                (AMHOF.flopped_nut_wrap_on_rainbow_flop2 and (AMHOF.flopped_nut_wrap_on_rainbow_flop1 or (
                        AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_any_flush_draw_flop1))):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    # TODO: would I get it in if I had more, because I have quite a lot :)
                    # Or at least continue if someone 3bets, depending on SPR?
                    return 'CALL', False

        # bot_run21_1_recent scenario2 nut flush draw with nut wrap one flop
        # other flop I have wrap with higher than 10 flush draw
        # Full-ring I am first to act; I want to build a pot, and I have enough equity to put it in if necessary so defo want to BET.
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_second_nut_wrap_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_second_nut_wrap_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # My equity is too good to fold against any BET.
                return 'CALL', False

        # snips2_scneario2; heads up, but happy to do this multiway.
        # Same as above but other board I have top two pair above 10 with nut straight draw on any flop
        # I believe what makes this hand stronger is I have something 'made' on the flop
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_top_two_pair_above_ten_flop2 and AMHOF.flopped_nut_straight_draw_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_top_two_pair_above_ten_flop1 and AMHOF.flopped_nut_straight_draw_flop1):
            return 'BET', True

        # new_bot_run4 very similar to above, nut flush draw with second nut wrap/kinda nut wrap; J 9 8 on A 10 7 flop.
        # Other board is one-toned and I have two pair with top pair
        # Full-ring I am IP (second last to act) and checked to me -> BET
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_second_nut_wrap_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_second_nut_wrap_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if guy_to_right_bet_size and am_i_in_position_to_bettor and not has_it_been_three_bet:
                # TODO: should I call OOP to bettor? Can add here
                # TODO: if I bet and someone raises?
                return 'CALL', False

        # SIMILAR to above
        # new_bot_run30 scenario5 nut flush draw nut wrap one flop
        # Other flop inside straight draw and flush draw above 10 on straight completed flop*
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # new_bot_run5_scenario6 second nut wrap, but it makes the nut wrap with lowest card on rainbow flop
        # Other flop one toned-flush draw, I have top two pair and the top pair is K
        if (AMHOF.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop1 and AMHOF.is_flop1_rainbow and AMHOF.top_two_pair_with_ace_or_king_flop2 or
                (AMHOF.flopped_second_nut_wrap_making_nut_wrap_with_lowest_flop2 and AMHOF.is_flop2_rainbow and AMHOF.top_two_pair_with_ace_or_king_flop1)):
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # old_bot_run6_2_scenario3
        # top two pair above 10, high pair is ace.
        # Other flop nut wrap, both flops rainbow. BET
        # In this case there is a shorty who bet, and I would like to raise
        if (AMHOF.top_two_pair_with_ace_or_king_flop1 and AMHOF.is_flop1_rainbow and AMHOF.flopped_nut_wrap_on_rainbow_flop2) or \
                (AMHOF.top_two_pair_with_ace_or_king_flop2 and AMHOF.is_flop2_rainbow and AMHOF.flopped_nut_wrap_on_rainbow_flop1):
            if short_stack_bet and not has_it_been_three_bet:
                return 'BET', False
            if in_position:
                return 'BET', False


        # new_bot_run4_scenario3; nut straight draw (unorthodox see test function comments) on rainbow flop
        # Other flop nut straight with second nut flush draw (but coding up 10 or higher flush draw)
        if AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_nut_straight_draw_flop2 and (
                AMHOF.flopped_flush_draw_above_ten_flop1 or AMHOF.flopped_flush_draw_above_ten_flop2):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor and my_SPR_before_any_betting >= 4 and lowest_spr_of_bettors_and_callers >= 4:
                return 'CALL', False

        # bot_run46 scenario5 flopped nut closed straight with flush draw above ten one flop and anything rated on other
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flopped_flush_draw_above_ten_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_flush_draw_above_ten_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO: bet get it in? - my hand is super strong; below was CALL initially
                return 'BET', False

        # bot_run47_scenario6 flopped some straight with nut flush draw, I have two blockers to nut straight and one on the other flop
        # On other flop I have top set on straight completed board.
        if (AMHOF.flopped_set_flop1_completing_closed_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_some_straight_flop2) or \
                (AMHOF.flopped_set_flop2_completing_closed_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_some_straight_flop1):
            return 'BET', True

        # Inspo from bot_run47 scenario 6; if I have top set one flop and nut flush draw other flop and straight completed
        # on both flops, I should call a BET, but FOLD to 3-bet.
        # In fact can generalise to any flop; not just ones where straight completed.
        # TODO: if I have some straight or wrap draw on nut flush draw flop, I should get it in, a lot of equity
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop2 =='top') or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop1 == 'top'):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run63_scenario8 nut flush draw on straight completed (or nothing completed) flop.
        # Other flop I have top two pair one-toned flop. Checked to me in position -> BET
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_flop2 and not AMHOF.flop2_two_toned) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_flop1 and not AMHOF.flop1_two_toned):
            if not guy_to_right_bet_size:
                if in_position:
                    return 'BET', False

        # If in_position, it is flowing through above to bet, but in this scenario I am third last to act in a 6 table game
        # old_bot_run6_2_scenario1
        # nut flush draw inside straight draw one flop and top two pair on rainbow flop nothing completed;
        # 6 players in pot and I am third last to act, checked to me -> BET
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.is_flop2_rainbow and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.is_flop1_rainbow and AMHOF.nothing_completed_flop1):
            if no_players_in_pot >=6 and no_players_to_act_ahead_of_me <= 2:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-bluffing BLANKET
        # See bot_run120_scenario2 of why you only want to make it 3-ways max to run this SEMI BLUFF
        # Above I cover scenarios with combis of strong and monster and weak draws, here mainly is for made_hand_but_pot_dominated
        if (hand_ratings_flop1_summary.get('weak_draw') and any([hand_ratings_flop2_summary.get('monster_draw'),
                                                                 hand_ratings_flop2_summary.get('strong_draw'),
                                                                 ])) or\
           (hand_ratings_flop2_summary.get('weak_draw') and any([hand_ratings_flop1_summary.get('monster_draw'),
                                                                 hand_ratings_flop1_summary.get('strong_draw'),
                                                                 ])) or\
           (hand_ratings_flop1_summary.get('made_hand_but_pot_dominated') and any([hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop2_summary.get('strong_draw')])) or \
           (hand_ratings_flop2_summary.get('made_hand_but_pot_dominated') and any([hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop1_summary.get('strong_draw')])):

            # N.B. Folding to 3-bet in all circumstance (unless SPR is very low?) - this is not a big pot hand.
            if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me== 0:
                if not guy_to_right_bet_size:
                    # bot_run12_flop - scenario2_strong_draw_and_weak_draw_in_position_full_ring (bet below)
                    return 'BET', False
            # If more players in pot or I am OOP better to see turn and be sure I am good

        # bot_run96_scenario2 I have AKQJ10 nut wrap on rainbow flop
        # Other flop I have two backdoor flushes on straight completes flop (with backdoor wrap but don't code this)
        if (AMHOF.flopped_two_backdoor_flush_draws_flop1 and AMHOF.AKQJ10_wrap_on_rainbow_flop2_board) or \
                (AMHOF.flopped_two_backdoor_flush_draws_flop2 and AMHOF.AKQJ10_wrap_on_rainbow_flop1_board):
            # only call if SPR is >= 4, it needs to be worth the call so more money to play behind to continue
            if my_SPR_before_any_betting >= 4 and highest_SPR_of_other_players_in_pot >= 4:
                # DO NOT bet out, even if IP because of the made straight, if someone raises you're getting rolled
                # and this is NOT the right play, better to take free card if checked to you, even if IP
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run41 AKQJ10 wrap on both flops; one is rainbow other not.
        # I have two pair too on rainbow and overpair on other.
        if (((AMHOF.AKQJ10_wrap_on_rainbow_flop1_board and AMHOF.AKQJ10_wrap_flop2) or (AMHOF.AKQJ10_wrap_on_rainbow_flop2_board and AMHOF.AKQJ10_wrap_flop1)) and
                ((AMHOF.flopped_any_two_pair_flop1 and AMHOF.overpair_on_flop2) or (AMHOF.flopped_any_two_pair_flop2 and AMHOF.overpair_on_flop1))):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO: consider 3-bet? if SPR higher. In particular if I call and there is SPR of say >= 4 (I think) then should call
                #   or any SPR where a bet and call on the turn will leave an SPR of 1 on the river.
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    if my_SPR_before_any_betting <= 4 or highest_SPR_of_other_players_in_pot <= 4:
                        return 'CALL', False


        # dr16_scenario1 nut flush draw on one flop, one-toned flush.
        # Other flop open-ended nut straight draw with top pair
        # I am IP full-ring; enough equity to get it in btw.
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flop1_one_toned and AMHOF.is_flop2_rainbow and AMHOF.flopped_nut_straight_draw_flop2 and (AMHOF.flop2_nums[0] in self.num_list or AMHOF.flopped_any_two_pair_flop2)) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flop2_one_toned and AMHOF.is_flop1_rainbow and AMHOF.flopped_nut_straight_draw_flop1 and (AMHOF.flop1_nums[0] in self.num_list or AMHOF.flopped_any_two_pair_flop1)):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            # I have enough equity to call even a 3-bet, but don't hate folding it either
                            # If I had backdoor wraps, which I do in this case, just need to code it out in fill_my_hand...
                            # I have two backdoor wraps in fact, one is nut one non-nutted, then get it in.
                            return 'CALL', False

        # new_bot_run1_scenario1; very similar to above but flop where I have nut flush draw is not two-toned, but it's kinda one; Q 5 3
        # I have nut flush draw and one overpair one flop and other one I have wrap with top pair and it is rainbow (non-nutted wrap, weakest one in fact)
        # Checked to me in position; BET
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.overpair_on_flop1 and AMHOF.is_flop2_rainbow and AMHOF.flopped_any_straight_or_wrap_draw_flop2 and (AMHOF.flop2_nums[0] in self.num_list or AMHOF.flopped_any_two_pair_flop2)) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.overpair_on_flop2 and AMHOF.is_flop1_rainbow and AMHOF.flopped_any_straight_or_wrap_draw_flop1 and (AMHOF.flop1_nums[0] in self.num_list or AMHOF.flopped_any_two_pair_flop1)):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # bot_run6 scenario3 flopped nut flush draw with (two) overpair(s) on one flop, other flop nothing completed
        # Two players at least shown interest, it's been BET but not three-bet, so I can call
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop1 and AMHOF.overpair_on_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2 and AMHOF.overpair_on_flop2) or \
              AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop2 and AMHOF.overpair_on_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1 and AMHOF.overpair_on_flop1):
                if number_of_bettors_and_callers >= 2 and guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run7_recent_scenario5 I have top two pair one flop >= 10, I have top pair of aces on
        # both flops, both flops are rainbow; BET from any position and fold to a raise.
        if ((AMHOF.flopped_top_two_pair_above_ten_flop1 or AMHOF.flopped_top_two_pair_above_ten_flop2) and 14 in self.num_list and
                14 in AMHOF.flop1_nums and 14 in AMHOF.flop2_nums and AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow):
            if not guy_to_right_bet_size:
                return 'BET', False

        # VERY similar to above and below; but there is a AKQJ10 straight completed on one flop
        # other flop nothing completed, and I have three pair on straight completed flop and top two pair at least (3 pair in scenairo)
        # on non-completed flop, and ACE on both.
        # I AM LAST TO ACT** CRUCIAL THIS. and checked to me.
        if 14 in self.num_list and 14 in AMHOF.flop1_nums and 14 in AMHOF.flop2_nums:
            if (AMHOF.is_straight_completed_on_flop1 and all(num >= 10 for num in AMHOF.flop1_nums) and all(num in self.num_list for num in AMHOF.flop1_nums) and
                AMHOF.flopped_top_two_pair_flop2 and (AMHOF.is_flop2_rainbow or AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_nut_flush_draw_blocker_flop2)) or \
                (AMHOF.is_straight_completed_on_flop2 and all(num >= 10 for num in AMHOF.flop2_nums) and all(num in self.num_list for num in AMHOF.flop2_nums) and
                    AMHOF.flopped_top_two_pair_flop1 and (AMHOF.is_flop1_rainbow or AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_nut_flush_draw_blocker_flop1)):
                if no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # VERY SIMILAR TO ABOVE - I have top pair of aces on both flops;
        # new_bot_run25 scenario9
        # top two pair one flop where second card is >= 10 ; rainbow flop
        # Other flop I have second nut flush draw with inside straight draw, just top pair.
        if ((AMHOF.flopped_top_two_pair_flop1 and 14 in AMHOF.flop1_nums and AMHOF.is_flop1_rainbow and 14 in AMHOF.flop2_nums and
             AMHOF.flopped_second_nut_flush_draw_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2)) or
            (AMHOF.flopped_top_two_pair_flop2 and 14 in AMHOF.flop2_nums and AMHOF.is_flop2_rainbow and 14 in AMHOF.flop1_nums and
             AMHOF.flopped_second_nut_flush_draw_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1))):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 10:
                        return 'CALL', False

        # bot_run23_recent_scenario1 bottom set on a one-toned straight board,
        # other flop is dry and I have top pair
        # I am IN POSITION
        if (AMHOF.flopped_what_set_flop1 and AMHOF.flop1_one_toned and AMHOF.is_flop1_rainbow and AMHOF.flopped_top_pair_on_dry_flop2 and (14 in AMHOF.flop2_nums or 13 in AMHOF.flop2_nums)) or \
                (AMHOF.flopped_what_set_flop2 and AMHOF.flop2_one_toned and AMHOF.is_flop2_rainbow and AMHOF.flopped_top_pair_on_dry_flop1 and (14 in AMHOF.flop1_nums or 13 in AMHOF.flop1_nums)):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # TODO: not so keen on continuing if someone bets, my hand isn't strong. THINK about it.

        # new_bot_run30_scenario14
        # full-ring ip (actually only 4 players including me), checked to me
        # I have top two pair on DRY-flop.
        # other flop I have any set (lowest in this case) with flush draw and nothing completed, it is one toned.
        if (AMHOF.flopped_what_set_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOF.dry_flop2 and
            AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_what_set_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.dry_flop1 and
                AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop1):
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False


        # bot_run23_recent_scenario3; top two pair above 10 on rainbow flop (top pait is A or K).
        # Other flop I have second nut flush draw with overpair and inside straight draw to nut straight.
        # SPR >= 12; I am IP to bettor. Or IP in general.
        if (AMHOF.flopped_top_two_pair_above_ten_flop1 and AMHOF.is_flop1_rainbow and (14 in AMHOF.flop1_nums or 13 in AMHOF.flop1_nums) and
                AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.overpair_on_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2) or \
            (AMHOF.flopped_top_two_pair_above_ten_flop2 and AMHOF.is_flop2_rainbow and (14 in AMHOF.flop2_nums or 13 in AMHOF.flop2_nums) and
             AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.overpair_on_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1):
            if my_SPR_before_any_betting >= 12 and (am_i_in_position_to_bettor or in_position):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
                elif not guy_to_right_bet_size:
                    return 'BET', False

        # ADD WHAT SCENARIO?
        if (AMHOF.is_flop1_rainbow and AMHOF.flop1_one_toned and AMHOF.flopped_top_pair_with_4_overcards_do_not_complete_straight_flop1 and hand_ratings_flop2_summary.get('monster_draw')) or \
              (AMHOF.is_flop2_rainbow and AMHOF.flop2_one_toned and AMHOF.flopped_top_pair_with_4_overcards_do_not_complete_straight_flop2 and hand_ratings_flop1_summary.get('monster_draw')):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO consider 3 -bet I think I have too much equity to fold?
                if not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run20_scenario2 rainbow both flops, top two pair one flop other flop nut straight draw.
        # two backdoor flush draws across both flops
        # I am in position to bettor and our SPR >= 7.
        # CALL a bet.
        if AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow:
            if (AMHOF.flopped_two_backdoor_flush_draws_flop1 or AMHOF.flopped_two_backdoor_flush_draws_flop2 or (
                    AMHOF.flopped_backdoor_some_flush_draw_flop1 and AMHOF.flopped_backdoor_some_flush_draw_flop2)):
                if (AMHOF.flopped_top_two_pair_flop1 and AMHOF.flopped_nut_straight_draw_flop2) or \
                        (AMHOF.flopped_top_two_pair_flop2 and AMHOF.flopped_nut_straight_draw_flop1):
                    if my_SPR_before_any_betting >= 7 and am_i_in_position_to_bettor:
                        if guy_to_right_bet_size and not has_it_been_three_bet:
                            return 'CALL', False
                    if no_players_to_act_ahead_of_me ==0:
                        if not guy_to_right_bet_size and my_SPR_before_any_betting >= 7:
                            return 'BET', False

        # new_bot_run9_2_scenario1
        # nut flush draw one flop one-toned flush, other flop I have second nut flush draw with inside straight draw
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flop1_one_toned and AMHOF.flop1_nums[0] in self.num_list and
            AMHOF.flopped_second_nut_flush_draw_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2)) or \
              (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flop2_one_toned and AMHOF.flop2_nums[0] in self.num_list and
                AMHOF.flopped_second_nut_flush_draw_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1)):
                 if my_SPR_before_any_betting <= 6 or highest_SPR_of_other_players_in_pot <= 6:
                     if not guy_to_right_bet_size:
                         return 'BET', False
        # new_bot_run25_scenario11 exactly same as above but instead of tone toned I have top two pair above 10;
        # N.B. not sure it should be considered two toned if two of the cards are > 10; less straight combis; only the AKQJ10 really.
        # Should consider changing it
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_above_ten_flop1 and
            AMHOF.flopped_second_nut_flush_draw_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2)) or \
              (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_above_ten_flop2 and
                AMHOF.flopped_second_nut_flush_draw_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1)):
                 if not guy_to_right_bet_size:
                     if in_position:
                        return 'BET', False
                 else:
                     if not has_it_been_three_bet:
                         return 'CALL', False

        # SEMI-BLUFF CALL if there's such a thing
        # new_bot_run25 scenario10, similar to the above
        # Middle set with second nut flush draw one flop plus inside straight draw
        # I am IP to bettor and my_spr >= 20 (i.e. it is a small bet)
        if (AMHOF.flopped_what_set_flop1 and AMHOF.flopped_second_nut_flush_draw_flop1 and (AMHOF.flopped_inside_straight_draw_on_flop1 or AMHOF.flopped_any_straight_or_wrap_draw_flop1) and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_what_set_flop2 and AMHOF.flopped_second_nut_flush_draw_flop2 and (AMHOF.flopped_inside_straight_draw_on_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2) and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and my_SPR_before_any_betting >= 20:
                return 'CALL', False

        # new_bot_run22_scenario3;
        # wrap on one flop and inside straight draw to nut straight, there is a flush draw that
        # I dont have but I backdoor nut flush draw.
        # Other flop top two pair, open-ended nut straight draw and wrap draw, and nut flush draw.
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.flopped_any_straight_or_wrap_draw_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.flopped_any_straight_or_wrap_draw_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                # TODO: consider if it has been 3-bet. My equity is not bad at all 3 ways.

        # new_bot_run23_scenario9
        # open_ended nut straight draw with nut flush draw and top pair
        # other flop I have top pair, two low cards on flop and I have 3 overs that DO NOT complete the low straight
        # (I have an inside straight draw too but won't code it)
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flop2_nums[0] in self.num_list and
                AMHOF.flopped_top_pair_with_three_overs_to_two_low_nums_flop2 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flop1_nums[0] in self.num_list and
                AMHOF.flopped_top_pair_with_three_overs_to_two_low_nums_flop1 and AMHOF.nothing_completed_flop1):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run21 I have nut flush draw with inside AKQJ10 straight draw
        # other flop is rainbow and I have overpair. Also code any two pair
        # SPR >= 6 btw myself or opp
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.is_flop2_rainbow and (AMHOF.overpair_on_flop2 or AMHOF.flopped_any_two_pair_flop2)) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.is_flop1_rainbow and (AMHOF.overpair_on_flop1 or AMHOF.flopped_any_two_pair_flop1)):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run16_scenario2;
        # top two/three pair where highest num is A or K, one-toned flush
        # Other flop rainbow with open-ended straight draw and backdoor wrap
        # I am IP to bettor and SPR >= 15.
        if (AMHOF.top_two_pair_with_ace_or_king_one_toned_flop1 and AMHOF.flop1_nums[2] in self.num_list and AMHOF.flop1_one_toned and
            AMHOF.is_flop2_rainbow and AMHOF.flopped_any_straight_draw_flop2 and AMHOF.flopped_backdoor_wrap_on_flop2) or \
            (AMHOF.top_two_pair_with_ace_or_king_one_toned_flop2 and AMHOF.flop2_nums[2] in self.num_list and AMHOF.flop2_one_toned and
                AMHOF.is_flop1_rainbow and AMHOF.flopped_any_straight_draw_flop1 and AMHOF.flopped_backdoor_wrap_on_flop1):
                 if my_SPR_before_any_betting >= 15 and am_i_in_position_to_bettor:
                     if guy_to_right_bet_size and not has_it_been_three_bet:
                         return 'CALL', False

        # old_bot_run7_scenario9_2
        # Four card nut wrap on rainbow flop
        # And other flop drawing to any nuts, should BET out if checked to me, I have a lot of equity.
        # And only CALL a three-bet if I have something strong on other flop
        if (AMHOF.flopped_four_card_nut_wrap_on_flop1 and (
                hand_ratings_flop2_summary.get('monster_draw') or AMHOF.flopped_any_straight_or_wrap_draw_flop2 or AMHOF.flopped_what_set_flop2)) or \
           (AMHOF.flopped_four_card_nut_wrap_on_flop2 and (
                hand_ratings_flop1_summary.get('monster_draw') or AMHOF.flopped_any_straight_or_wrap_draw_flop1 or AMHOF.flopped_what_set_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                # else:
                    # TODO: come back to add 3-bet; should have something strong here on board where I don't have 4 card wrap
                    #   especially on flop where two cards to come!

        # new_bot_run29_scenario2 middle set with top set blockers on two-toned flop
        # other flop I have open-ended straight draw on rainbow flop
        # it has been BET, I should for sure CALL (argument for raising, but I prefer a CALL)
        if (AMHOF.flopped_middle_set_with_top_set_blockers_flop1 and (AMHOF.is_flop2_rainbow or AMHOF.flopped_flush_draw_above_ten_flop2) and AMHOF.flopped_nut_straight_draw_flop2) or \
                (AMHOF.flopped_middle_set_with_top_set_blockers_flop2 and (AMHOF.is_flop1_rainbow or AMHOF.flopped_flush_draw_above_ten_flop1) and AMHOF.flopped_nut_straight_draw_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet and am_i_in_position_to_bettor:
                return 'CALL', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # new_bot_run_37_scenario8; fill-ring oop checked to me
        # middle set with top set blocker on rainbow (or flush draw where I have above 10 flush draw)
        # other flop inside straight draw with above 10 flush draw and either overpair or top pair
        if (AMHOF.flopped_middle_set_with_top_set_blockers_flop1 and (AMHOF.is_flop1_rainbow or AMHOF.flopped_flush_draw_above_ten_flop1) and
            AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.flopped_flush_draw_above_ten_flop2 and (AMHOF.overpair_on_flop2 or AMHOF.flop2_nums[0] in self.num_list)) or \
                (AMHOF.flopped_middle_set_with_top_set_blockers_flop2 and (AMHOF.is_flop2_rainbow or AMHOF.flopped_flush_draw_above_ten_flop2) and
                    AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.flopped_flush_draw_above_ten_flop1 and (AMHOF.overpair_on_flop1 or AMHOF.flop1_nums[0] in self.num_list)):
            if my_SPR_before_any_betting <= 4 or SPR_of_table_not_including_me <= 6:
                return 'BET', False
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO: consider 3-bet, if we are here SPR is higher than 5.
                if am_i_in_position_to_bettor and not has_it_been_three_bet:
                    return 'BET', False

        # old_bot_run5_scenario7;
        if (AMHOF.flopped_top_two_pair_above_ten_flop1 and AMHOF.flopped_top_two_pair_above_ten_flop2 and AMHOF.is_flop1_rainbow and AMHOF.is_flop2_rainbow and
            AMHOF.num_list[0] == 14 and (14 in AMHOF.flop1_nums or 14 in AMHOF.flop2_nums) and (AMHOF.flop1_nums[1] == AMHOF.flop2_nums[0] or AMHOF.flop1_nums[0] == AMHOF.flop2_nums[1])):
            if not guy_to_right_bet_size:
                return 'BET', False

        # check folding, hand not strong enough
        if not guy_to_right_bet_size:
            print('# everyone checked behind me, so I am checking')
            logging.info('# everyone checked behind me, so I am checking')
            return 'CALL', False
        else:
            print('# someone bet, my hand is not strong enough to continue')
            logging.info('# someone bet, my hand is not strong enough to continue')
            return 'FOLD', False

    #     Reminder for CHECK-RAISING ON THE FLOP**:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
