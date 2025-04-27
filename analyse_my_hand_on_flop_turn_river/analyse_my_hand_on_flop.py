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

        self.pot_size = pot_size
        self.my_position = my_position
        self.num_list = num_list
        self.suit_list = suit_list
        self.big_blind = big_blind

    def flopped_nut_house(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                          AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                          my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                          has_it_been_three_bet, no_players_in_pot):
        if AMHOF.flopped_nut_house_on_flop1 and AMHOF.flopped_nut_house_on_flop2:
            return 'BET', True

        # CLOSED nut house (where paired card is 10 or higher and non-paired 9 or higher)
        # bot_run63_scenario2 flopped nut 'locked' house on one of the flops
        # TODO: later consider if it has been raised, and add continuation on turn if someone calls! And if nut locked house changes or does not;
        # I may already have a continuation on the turn if nut house doesn't change and I am aggressor on flop.
        # bot_run60_scenario7 I have lots of backdoors and flush draw on other flop -> GET IT IN
        if AMHOF.flopped_locked_nut_house_on_flop1 or AMHOF.flopped_locked_nut_house_on_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if (AMHOF.flopped_locked_nut_house_on_flop1 and (
                        AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_backdoor_wrap_on_flop2 or
                        AMHOF.flopped_top_two_pair_flop2 or any(
                    [hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]) or \
                        flopped_something_weak_flop2)) or \
                        (AMHOF.flopped_locked_nut_house_on_flop2 and (
                                AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_backdoor_wrap_on_flop1 or
                                AMHOF.flopped_top_two_pair_flop1 or any(
                            [hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary]) or \
                                flopped_something_weak_flop1)):
                    # GETTING IT IN
                    return 'BET', False

        # Nut house with something strong on the other flop.
        # bot_run2 scenario1_nut_house_with_nut_flush_draw_and_something_made_ob
        if (AMHOF.flopped_nut_house_on_flop1 and any([
                         hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')])) or \
                (AMHOF.flopped_nut_house_on_flop2 and any([
                         hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')])):
            return 'BET', True  # bet get it in

        # bot_run40_scenario5
        if (AMHOF.flopped_nut_house_on_flop1 and hand_ratings_flop2_summary.get('weak_draw')) or \
            (AMHOF.flopped_nut_house_on_flop2 and hand_ratings_flop1_summary.get('weak_draw')):
            # Opp may not have nut house - so check raise
            return 'BET', True  # COME BACK IF THIS IS TOO AGGRO.
        # semi-bluff/equity spot nut house one flop, but nothing on other flop and that flop nothing is completed
        if (AMHOF.flopped_nut_house_on_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_house_on_flop2 and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # Fold to three-bet, likelihood someone has same nut house, but with something on other board.
                        return 'CALL', False
            else:
                # it's exactly the same as above, but I will want to add more nuances later.
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        # Fold to three-bet, likelihood someone has same nut house, but with something on other board.
                        return 'CALL', False

        # bot_run35_scenario1 nut house one flop other flop nothing but straight is completed
        # Checked to me I am last to act, should bet as semi-bluff
        if AMHOF.flopped_nut_house_on_flop1 or AMHOF.flopped_nut_house_on_flop2:
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me <= 1:
                    return 'BET', True
        


        # check/folding, hand not strong enough to continue
        if not guy_to_right_bet_size:
            return 'CALL', False
        return 'FOLD', False

    def board_paired_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                             my_SPR, my_SPR_before_any_betting, extra_information,
                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                             has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                             higest_SPR_of_other_players_in_pot, danger_zone_spr,
                             player_plaques, my_position):
        
        # Treat nut house separately
        if AMHOF.flopped_nut_house_on_flop1 or AMHOF.flopped_nut_house_on_flop2:
            return self.flopped_nut_house(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                          AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                          my_SPR, extra_information, flopped_something_weak_flop1, flopped_something_weak_flop2,
                                          has_it_been_three_bet, no_players_in_pot)

        # ADD LATER POTENTIALLY:
        # if SPR is <= 1; main function I believe covers this - double check.

        # I have non-shared nut house on flop (i.e. absolute nuts non-shared)
        if AMHOF.nut_house_not_shared_flop1 or AMHOF.nut_house_not_shared_flop2:
            # later can add more complex stuff if other board is completed etc, but for now bet/check-raise and get it in.
            return 'BET', True

        # bot_run8 scenario2_trips_top_card_paired_fourth_card_on_other_flop
        # I am only losing if someone has the under-house on the flop I have trips on
        if (AMHOF.trips_tcp_not_shared_flop1 and (AMHOF.nothing_completed_flop2 or AMHOF.is_straight_completed_on_flop2 or any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]))) or \
                (AMHOF.trips_tcp_not_shared_flop2 and (AMHOF.nothing_completed_flop1 or AMHOF.is_straight_completed_on_flop1 or any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary]))):
            # I have trips on top card paired flop and the fourth card to make trips is on the other flop!
            # I think the only caution is if other flop is completed. But even then I'd get it in.
            if not guy_to_right_bet_size:
                return 'BET', True
            else:
                if has_it_been_three_bet:
                    return 'BET', False  # can make more money I think calling here rather than raising, NO, on second thought you want to bloat the pot.
                                         # if other board is complete, then I would just call a three-bet.
                else:
                    return 'BET', True  # if I am OOP to bettor I prefer a raise than call.
        # Same as above but IF OTHER FLOP IS completed, play with more caution and hit the house first before going ham
        if (AMHOF.trips_tcp_not_shared_flop1 and (AMHOF.is_board_paired_on_flop2 or AMHOF.is_flush_completed_on_flop2)) or \
                (AMHOF.trips_tcp_not_shared_flop2 and (AMHOF.is_board_paired_on_flop1 or AMHOF.is_flush_completed_on_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # bot_run22_scenario4_trips_underpaired_non_shared
        # Similar to the above but bottom card paired this time
        # BET from any position if raised lean towards fold, I wanted to continue if other board I have
        # something strong but don't think I want to unless SPR is low.
        # Even if someone bet I am on shaky grounds. Final thoughts are that this is a small/medium pot hand.
        # I don't want to go crazy as I could be dominated.
        if AMHOF.trips_bcp_not_shared_flop1 or AMHOF.trips_bcp_not_shared_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet and am_i_in_position_to_bettor:
                    # Fold to three-bet, good chance someone has over-house
                    return 'CALL', False

        # Similar to directly below where I have trips with 3 or more overs,
        # but I have something very strong on other flop like set or monster_draw. Get it in.
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and
                any([AMHOF.flopped_what_set_flop2 or hand_ratings_flop2_summary.get('monster_draw')])) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and
                any([AMHOF.flopped_what_set_flop1 or hand_ratings_flop1_summary.get('monster_draw')])):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # From scenario?? late December 2024; trips top card paired 3 or more overs + nut flush or nut wrap draws other board -> BET
        if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
           (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    
                    # Someone definitely has the house if 3-bet
                    # I think only continue if I have something strong (anything rated but weak_draw) on the other flop
                    # I have 36% to hit my nut house with the 3 overcards.
                    if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary if rated != 'weak_draw'])) or \
                                (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary if rated != 'weak_draw'])):
                        if no_players_to_act_ahead_of_me <= 1 or am_i_in_position_to_bettor:
                            # I think position is important to realise the implied odds for when you hit.
                            return 'CALL', False
                        else:
                            # but I think I have too much equity to fold,
                            # unless SPR is in the danger zone, then I think I can fold
                            if danger_zone_spr:
                                print('danger_zone SPR in board paired, I have good equity but not enough to continue?')
                                logger.error('danger_zone SPR in board paired, I have good equity but not enough to continue?')
                                return 'FOLD', False
                            else:
                                return 'CALL', False
        
        # bot_run7 scenario5 trips on both boards, one top card paired and other non-top card paired
        # To generalise, let's say if trips both boards, then bet if not bet.
        # If bet, call. If three bet, only call if you have top card paired trips with 3 or more overs on one of the flops.
        if AMHOF.flopped_trips_tcp_flop1 and AMHOF.flopped_trips_tcp_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    # careful here, I don't really want to get it in unless I have nuts
                    if AMHOF.flopped_trips_tcp_three_more_overcards_flop1 or AMHOF.flopped_trips_tcp_three_more_overcards_flop2:
                        if danger_zone_spr:
                            print('danger_zone SPR in board paired, I have good equity but not enough to continue?')
                            logger.error('danger_zone SPR in board paired, I have good equity but not enough to continue?')
                            return 'FOLD', False
                        else:
                            return 'CALL', False
        
        # All scenarios with NON-NUTTED houses: 1) under-house, 2) trips, 3) nut house with over-house avail
        if no_players_to_act_ahead_of_me <= 1:
            if not guy_to_right_bet_size:
                if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_tcp_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2) or \
                   (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_tcp_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1):
                    # TODO: I think I should add here to only bet if the pot is not huge, it could be if it was 3-bet pre_flop
                    # but then again would I not want to bet even moreso if I hit something decent after it was 3-bet preflop?
                    return 'BET', False
            else:
                if (AMHOF.flopped_trips_tcp_three_more_overcards_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                        (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2 or any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                   (AMHOF.flopped_trips_tcp_three_more_overcards_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                        (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1 or any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
                    if not has_it_been_three_bet and (my_SPR_before_any_betting >= 4 or higest_SPR_of_other_players_in_pot <= 1.5):
                        # if SPR is between 1.5 and 4, I prefer to fold and save money for better spots, as my hand could be dominated.
                        return 'CALL', False
                    if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:  # SPR too shallow to fold
                        return 'BET', False
                    # fold to 3-bet, unlikely someone 3-bets without having the nuts and you are being dominated...

        else:
            # bot_run32_scenario2 trips low card paired, only 2 overs. Top set nothing complete ob
            # I am OOP here, more than one player ahead of me to act
            if (AMHOF.flopped_underhouse_flop1 or AMHOF.flopped_trips_tcp_flop1 or AMHOF.flopped_house_with_overhouse_avail_flop1) and \
                any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                     hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),  # Consider removing this
                     hand_ratings_flop2_summary.get('strong_draw'),
                     hand_ratings_flop2_summary.get('monster_draw')]) or \
                (AMHOF.flopped_underhouse_flop2 or AMHOF.flopped_trips_tcp_flop2 or AMHOF.flopped_house_with_overhouse_avail_flop2) and \
                any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                     hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),  # Consider removing this
                     hand_ratings_flop1_summary.get('strong_draw'),
                     hand_ratings_flop1_summary.get('monster_draw')]):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet and not danger_zone_spr:
                        return 'CALL', False
                # As per above, fold to 3-bet, someone likely has the dominating hand..
        
        # bot_run12 - scenario4_trips_under_card_paired_with_three_or_more_over-cards_nothing_complete_ob
        # This was betting with 4 people ahead, and I didn't have much on ob, doesn't seem quite right
        # bot_run28_scenario5 trips with 3 over-cards and nothing much on ob
        if (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop1 and flopped_something_weak_flop2) or \
                (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop2 and flopped_something_weak_flop1):
            # TO BE CLEAR: This is a one and done type deal - if anyone bets behind me -> FOLD.
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
            else:
                # bot_run41_scenario2 trips with 3 more overcards, open ended straight with overpair other flop
                # quite hard for someone to raise, unless they have overhouse or nut house with overhouse avail - so FOLDING if any 3-bet.
                if not guy_to_right_bet_size:
                    return 'BET', False
        
        # bor_run42_scenario3 similar to above but I have monster draw on other flop
        # My logic is if straight completed where I have monster draw -> GET IT IN as someone
        # could have bet with nut straight.
        # If not nut straight compelted, be more careful as someone could have over-house or nut house
        if (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop1 and hand_ratings_flop2_summary.get('monster_draw')) or \
            (AMHOF.flopped_non_top_card_paired_trips_three_more_overcards_flop2 and hand_ratings_flop1_summary.get('monster_draw')):
            if (AMHOF.is_board_paired_on_flop1 and AMHOF.is_straight_completed_on_flop2) or \
                    (AMHOF.is_board_paired_on_flop2 and AMHOF.is_straight_completed_on_flop1):
                return 'BET', True
            else:
                if guy_to_right_bet_size:
                    return 'CALL', False
                else:
                    return 'BET', True
        
        # late_December_2024 Scenario2; trips one board and nut flush draw other
        if (AMHOF.flopped_trips_flop1 and AMHOF.nut_flush_draw_flop2) or \
                (AMHOF.flopped_trips_flop2 and AMHOF.nut_flush_draw_flop1):
            if no_players_in_pot <= 3 or no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
        
        # semi -bluffs
        # bot_run13 - scenario8_second_set_kings_noth_complete_one_flop_board_paired_low_ob
        if (any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                hand_ratings_flop1_summary.get('strong_draw'),
                hand_ratings_flop1_summary.get('monster_draw')]) and AMHOF.high_or_low_paired_board_flop2 == 'low') or \
            (any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                  hand_ratings_flop2_summary.get('strong_draw'),
                  hand_ratings_flop2_summary.get('monster_draw')]) and AMHOF.high_or_low_paired_board_flop1 == 'low'):
            # ANY 3-bets -> FOLD, my hand is not-nutted. But could be on the turn! So continue if just singular bet.
            if no_players_to_act_ahead_of_me <= 1 and my_SPR_before_any_betting >= 9 and higest_SPR_of_other_players_in_pot >= 9:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF, if I have monster draw one board and other board paired, checked to me in IP -> BET
        # One thing, I wouldn't want to do this if SPR was too low! (I think)
        # Just bet for now and see what happens, worst thing I have monster draw on OB
        # Similar but separate to above, bot_run63_scenario3 with made_nuts_but_likely_to_change (I had 'top' set on other board)
        
        if ((hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change')) and AMHOF.is_board_paired_on_flop2) or \
                ((hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change')) and AMHOF.is_board_paired_on_flop1):
            # CONSIDER changing this to take a free card? If too much resistance, but I do like this semi-bluff
            # I think can make the below SPR 3 instead of 5. It is a one and done bluff, but if I improve on turn I will go all in.
            # Otherwise since I am in position I will take free card!
            if no_players_to_act_ahead_of_me <= 1 and my_SPR_before_any_betting >= 5 and higest_SPR_of_other_players_in_pot >= 5:
                if not guy_to_right_bet_size:
                    return 'BET', False
            # FOLD to any raises, unless SPR is super low like < 1. Then I'm priced in.

        # bot_run23_scenario3 trips btp one flop and top two pair noth complete ob, checked to me IP
        # Look at how it ends! - someone has house.
        # This is almost a semi-bluff, and only do it with <= 3 players in pot.
        if (AMHOF.trips_bcp_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.trips_bcp_flop2 and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3:
                if not guy_to_right_bet_size:
                    return 'BET', False
        
        # bot_run41_scenario5 I have nut flush other flop paired two people showing interest and highest SPR <= 5 between me and opps
        if (AMHOF.flopped_nut_flush_flop1 and AMHOF.is_board_paired_on_flop2) or (AMHOF.flopped_nut_flush_flop2 and AMHOF.is_board_paired_on_flop1):
            if my_SPR_before_any_betting <= 5 or higest_SPR_of_other_players_in_pot <= 5:
                if sum(player_plaques[plaques] in ('orange', 'pink', 'green') for plaques in player_plaques if plaques != my_position) >= 2:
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

        # Semi bluff
        # bot_run42 scenario1 A Q Q I have Q only and IP, and other flop not completed
        if (AMHOF.flopped_trips_flop1 and AMHOF.high_or_low_paired_board_flop1 == 'low' and AMHOF.flop1_nums[0] in (14, 13, 12) and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_trips_flop2 and AMHOF.high_or_low_paired_board_flop2 == 'low' and AMHOF.flop2_nums[0] in (14, 13, 12) and AMHOF.nothing_completed_flop1):
            if not guy_to_right_bet_size and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                return 'BET', False

        # bot_run63_scenario7 I am in position nut flush one board and other is paired
        if AMHOF.flopped_nut_flush_flop1 or AMHOF.flopped_nut_flush_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # TODO: add further scenarios here if one board is paired and I have no part of it
                return 'CALL', False

        # SEMI Bluff
        # bot_run70_scenario3 I have flush above 10, and nothing on paired board
        # I am in position and checked to me -> BET
        # if AMHOF.flopped_nut_flush_draw_above_ten_flop1???

        
        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flush_completed_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                danger_zone_spr, no_players_in_pot, higest_SPR_of_other_players_in_pot):
        """In this function no need to consider any combinations of board pairing,
        only boards where flush completed, and other flop either:
            - nothing completed
            - flush completed
            - straight completed
        """
        
        # semi-bluff in position
        # I have something decent/strong on other flop
        if AMHOF.is_flush_completed_on_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop2_summary.get('strong_draw'),
                         hand_ratings_flop2_summary.get('monster_draw')]) or \
            AMHOF.is_flush_completed_on_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                         hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                         hand_ratings_flop1_summary.get('strong_draw'),
                         hand_ratings_flop1_summary.get('monster_draw')]):
            # TODO: one fear, and it's not just here is that if there are lots of players in the
            # pot, and it was just raised pre_flop and then lots of calls, the pot will be
            # quite big, and I don't want to semi-bluff these spots; variance is very high.
            # so need to add more requirements that it is max 3 players.
            if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                # can change later but I don't want to run this unless less players in pot
                if not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 3:
                        return 'BET', False  # fold to any resistance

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
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                # 2 is chosen at a whim - can change later if this is ridiculous
                return 'BET', False
            if no_players_to_act_ahead_of_me <= 1:
                if guy_to_right_bet_size:
                    if has_it_been_three_bet:  # definitely fold to 3-bet
                        return 'FOLD', False
                    else:
                        if not danger_zone_spr:
                            return 'CALL', False
                else:
                    # I want to add danger_zone_spr here but I don't think so, just bet if checked to you
                    # this late and fold to any raise.
                    return 'BET', False  # fold to 3-bet

        # See bot_run8 scenario4, I have top set on the made flush board and the flush - though having the flush doesn't matter a huge deal
        # On other flop top set and nut flush draw. Equity wise I should bet, I have just under 30%, and other flop you have a lot, at least 70?
        # So in total 50% is reached at least so you want to bet, and call any 3-bets etc, or even go all in to make it easier on turn and river.
        # TODO: add nut flush draw nut wrap to the combi below?
        if (AMHOF.flopped_any_set_nut_flush_draw_flop1 and AMHOF.flopped_any_set_on_made_flush_flop2) or \
                (AMHOF.flopped_any_set_nut_flush_draw_flop2 and AMHOF.flopped_any_set_on_made_flush_flop1):
            # Enough quite to go all in on flop.
            # TODO: check on turn you are not folding if you don't hit house, you have enough equity to call any bet to see river.
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # SEMI-BLUFF, if I have monster draw one board and other board flush completed, checked to me in IP -> BET
        # One thing, I wouldn't want to do this if SPR was too low! (I think)
        # Just bet for now and see what happens, worst thing I have monster draw on OB
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.is_flush_completed_on_flop2) or \
                (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.is_flush_completed_on_flop1):
            if no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                # If more players take the free card and hit the nuts on the turn before betting
                if not guy_to_right_bet_size:
                    return 'BET', False
            # FOLD to any raises, unless SPR is super low like < 1. Then I'm priced in.

        # bot_run63_scenario6 I have second nut flush and straight complete on other board
        # I am last to act. Should BET as SEMI-bluff/for value
        if (AMHOF.flopped_second_nut_flush_flop1 and (AMHOF.nothing_completed_flop2 or AMHOF.is_straight_completed_on_flop2)) or \
            (AMHOF.flopped_second_nut_flush_flop2 and (AMHOF.nothing_completed_flop1 or AMHOF.is_straight_completed_on_flop1)):
            if no_players_to_act_ahead_of_me <= 1 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    return 'BET', False
        
        # bot_run60_scenario9 top set one flop, some set on flush completed board.
        # im in position and checked to me -> BET.
        # Consider SPR if raised, I can never be in too bad a position
        if (AMHOF.flopped_what_set_flop1 == 'top' and AMHOF.is_flush_completed_on_flop2 and AMHOF.flopped_what_set_flop2) or \
                (AMHOF.flopped_what_set_flop2 == 'top' and AMHOF.is_flush_completed_on_flop1 and AMHOF.flopped_what_set_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_top_set_no_made_straight_or_flush(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                  my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                                  higest_SPR_of_other_players_in_pot):
        
        # I have top set nothing complete on both flops
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return 'BET', True

        # top set + (1 / 1.5 / 2 / 3.5 / 4)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and any([hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'),
                                                                       hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change'),
                                                                       hand_ratings_flop2_summary.get('monster_draw'),
                                                                       hand_ratings_flop2_summary.get('strong_draw')])) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and any([hand_ratings_flop1_summary.get('made_hand_unlikely_to_change'),
                                                                         hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change'),
                                                                         hand_ratings_flop1_summary.get('monster_draw'),
                                                                         hand_ratings_flop1_summary.get('strong_draw')])):
            # I have nut nut basically so get as much money in as possible
            return 'BET', True
        

        # bot_run70_scenario1
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_any_straight_draw_flop2 and AMHOF.flopped_any_flush_draw_flop2) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_any_straight_draw_flop1 and AMHOF.flopped_any_flush_draw_flop1):
            return 'BET', True
        # bot_run70_scenario1 bot this and the above scenarios are from this bot_run, this one is real above is
        # similar scenario, see comments of the test function
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.flopped_top_two_pair_flop2 and (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_any_straight_draw_flop2)) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.flopped_top_two_pair_flop1 and (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_any_straight_draw_flop1)):
            return 'BET', True
        
        # top set + made_but_potential_dominated_hand
        # See bot_run8 scenario3 (I had this as directly above - but with made_but_potential_dominated_hand I don't want to get stacks in)
        # I want to see the turn cheaply or be the aggro until I know I have the best hand based on play or based on the turn card**
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('made_hand_but_pot_dominated')) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('made_hand_but_pot_dominated')):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # Vulnerable hand potentially, play it passively OOP
                # TODO: add more details later, if my top set is on one toned flop, and if I have any chance of hitting nuts on other board
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False
        
        # top set and nut wrap + weak_draw other flop
        # bot_run42_scenario9
        if (AMHOF.flopped_top_set_nut_wrap_flop1 and (hand_ratings_flop2_summary.get('weak_draw') or hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('monster_draw')) or
                (AMHOF.flopped_top_set_nut_wrap_flop2 and (hand_ratings_flop2_summary.get('weak_draw') or hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('monster_draw')))):
            """
            Weirdly you don't want just anything rated, because you want to be drawing on the other board! 
            Is that right? - Yes, definitely right.
            """
            return 'BET', False

        
        # top set + weak_draw
        # bot_run13_scenario5 - top_set_noth_complete_and_weaker_draw_ob_both_flops_one_toned
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and hand_ratings_flop2_summary.get('weak_draw') and (AMHOF.flop1_one_toned or AMHOF.dry_flop1)) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and hand_ratings_flop1_summary.get('weak_draw') and (AMHOF.flop2_one_toned or AMHOF.dry_flop2)):
            return 'BET', True

        # bot_run74_scenario1; this was running through the below code before, but I think
        # getting it in is not a bad idea. I have top set on two-toned flop
        # other flop I have second nut flush draw and overpair (or can be top two pair or flush and striaght draw)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_two_toned and
            ((AMHOF.flopped_second_nut_flush_draw_flop2 and AMHOF.overpair_on_flop2) or (AMHOF.flopped_any_flush_draw_flop2 and AMHOF.flopped_any_straight_draw_flop2) or AMHOF.flopped_what_set_flop2)) or \
           (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_two_toned and
             ((AMHOF.flopped_second_nut_flush_draw_flop1 and AMHOF.overpair_on_flop1) or (AMHOF.flopped_any_flush_draw_flop1 and AMHOF.flopped_any_straight_draw_flop1) or AMHOF.flopped_what_set_flop1)):
           return 'BET', True

        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and hand_ratings_flop2_summary.get('weak_draw') and AMHOF.flop1_two_toned) or \
            (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and hand_ratings_flop1_summary.get('weak_draw') and AMHOF.flop2_two_toned):
                # the weaker my hand the more I want to play in position.
                # unless I am in position I don't think it's a good idea to bloat the pot.
                if no_players_to_act_ahead_of_me <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # my top set is vulnerable, idea is to check/raise or raise the turn when
                    # board pairs or nothing completes where I have top set
                    return 'CALL', False
                return 'CALL', False  # I have enough equity to continue I believe, even if 3-bet.


        # Exactly as per scenario directly below this, but I have top two pair with ace on non-complete board
        # It is not rated (maybe worth rating weaker_draw that gets stronger on turn if nothing completes?)
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.top_two_pair_with_ace_or_king_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.top_two_pair_with_ace_or_king_flop1):
            return 'BET', True

        # top set + nothing completed on other board (I don't have anything rated on other board)
        # overall hand isn't super strong, so only be aggro in position
        # From bot_run8 scenario1_on_flop
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.nothing_completed_flop1):
            # I am in position
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if not guy_to_right_bet_size:
                if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned) or \
                        (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned):
                    # I think OK to bet if the flop is drier where I have top set
                    return 'BET', False
                else:
                    # Otherwise check and take a free card
                    return 'CALL', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # bot_run43_scenario1 top set one-toned flop, other flop dry and I have top pair or overpair
        # should BET out even OOP.
        if (AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flop1_one_toned and AMHOF.dry_flop2 and ((AMHOF.flop2_nums[0] in self.num_list) or AMHOF.overpair_on_flop2)) or \
                (AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flop2_one_toned and AMHOF.dry_flop1 and ((AMHOF.flop1_nums[0] in self.num_list) or AMHOF.overpair_on_flop1)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    # not sure about how to react to a 3-bet, my hand is strong, but I have nothing on the other board.
                    # what I fear is someone having set on dry flop and some wrap on my flop where I have top set.
                    # then again they could have a lower set on my flop? hmmm
                    return 'CALL', False

        # From bot_run8 scenario3_top_set_with_second_nut_straight
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 and AMHOF.flopped_second_nut_straight_flop2:
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if AMHOF.flopped_what_set_flop2 or AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_any_straight_or_wrap_draw_flop2:
                            # I THINK? - someone most likely has the nut straight, but if I have a redraw.. worth calling or even getting it in
                            return 'CALL', False

        if AMHOF.flopped_top_set_no_made_flush_straight_flop2 and AMHOF.flopped_second_nut_straight_flop1:
            if no_players_to_act_ahead_of_me <= 1:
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
            if no_players_to_act_ahead_of_me <= 1 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    return 'BET', False
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
        
        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_any_set_nut_flush_draw_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                            my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                            flopped_something_weak_flop1, flopped_something_weak_flop2,
                                            higest_SPR_of_other_players_in_pot):
        """N.B. I rated any_set_nut_flush_draw in main ratings, so no need to add lots of scenarios here."""
        # top set nut flush draw + something rated ob
        # late_December_2024 scenario1_for_reference_only TOP SET WITH NUT FLUSH DRAW (str8 not completed) + anything rated on other board -> BET
        if (AMHOF.flopped_top_set_nut_flush_draw_flop1 and (any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary) or AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2)) or \
                (AMHOF.flopped_top_set_nut_flush_draw_flop2 and (any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary) or AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2)):
            return 'BET', True

        # Top set nut flush draw - NOW RATED AS made_hand_unlikely_to_change**
        # good chance I will hit absolute non-shared nuts on turn
        # below is a blanket to make sure we play it
        if AMHOF.flopped_top_set_nut_flush_draw_flop1 or AMHOF.flopped_top_set_nut_flush_draw_flop2:
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # regardless of other board, I think I would call this if it hasn't been 3-bet
                if not has_it_been_three_bet:
                    return 'CALL', False
                if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                    return 'BET', False
                if has_it_been_three_bet:
                    # only get it in if you have something on other board, else FOLD if your SPR is anything > 1.5
                    if (AMHOF.flopped_top_set_nut_flush_draw_flop1 and flopped_something_weak_flop2) or \
                            (AMHOF.flopped_top_set_nut_flush_draw_flop2 and flopped_something_weak_flop1):
                        return 'CALL', False

        # Check/Folding
        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flopped_nut_straight_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                     AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                     my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                     flopped_something_weak_flop1, flopped_something_weak_flop2,
                                     higest_SPR_of_other_players_in_pot):
        """
        This function will cover cases where I flopped nut straight and other board is not completed.
        Because if it was completed, it would have been picked up in a function higher up than this.
        """
        
        # Bot_run41_scenario1 - nut straight one flop, and overpair with (two) inside straight draws on other flop; I am IP
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_inside_straight_draw_on_flop2 and AMHOF.overpair_on_flop2) or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_inside_straight_draw_on_flop1 and AMHOF.overpair_on_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return True, 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False
            else:
                # Don't bet out if OOP
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return True, 'CALL', False

        # bot_run60_scenario10 identical to directly below this, but I have nut CLOSED straight one flop
        # other flop is one-toned and I have nut flush draw
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.flop2_one_toned and AMHOF.flopped_nut_flush_draw_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flop1_one_toned and AMHOF.flopped_nut_flush_draw_flop1):
            return True, 'BET', False

        
        # bot_run40_scenario4 nut straight one flop, two pair with top pair other board, quite dry, one-toned straight
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flop2_one_toned) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flop1_one_toned):
            if not guy_to_right_bet_size and no_players_to_act_ahead_of_me <= 1:
                return True, 'BET', False
            elif guy_to_right_bet_size and not has_it_been_three_bet:
                return True, 'CALL', False

        # bot_run70 scenario2 nut straight on rainbow flop with wrap redraw on
        # other flop straight completed but I have top two pair and flush draw (weak)
        
        if (AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop1 and AMHOF.flopped_top_two_pair_on_straight_completed_flop2 and AMHOF.flopped_any_flush_draw_flop2 and AMHOF.is_straight_completed_on_flop2) or \
                (AMHOF.flopped_nut_straight_with_nut_wrap_redraw_rainbow_flop2 and AMHOF.flopped_top_two_pair_on_straight_completed_flop1 and AMHOF.flopped_any_flush_draw_flop1 and AMHOF.is_straight_completed_on_flop1):
            return True, 'BET', False

        # bot_run46_scenario3 nut straight one flop, other board straight completed I don't have it but
        # I have straight draw. See the whole scenario I would have scooped!
        # (because of backdoor hearts)
        
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1 == 'C' and AMHOF.is_flop1_rainbow and
            AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop2 and (AMHOF.flopped_any_flush_draw_flop2 or AMHOF.flopped_backdoor_some_flush_draw_flop2)) or \
           (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.is_flop2_rainbow and
            AMHOF.flopped_non_nutted_straight_draw_on_straight_completed_flop1 and (AMHOF.flopped_any_flush_draw_flop1 or AMHOF.flopped_backdoor_some_flush_draw_flop1)):
            if guy_to_right_bet_size:
                if not has_it_been_three_bet:
                    return True, 'CALL', False
        
        # bot_run47_scenario9, Same as scenario below, but this time I have monsters on both flops; prefer to go for check raise
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and \
                (hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop2_summary.get('stronger_draw')) or \
            hand_ratings_flop2_summary.get('monster_draw') and hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and \
                (hand_ratings_flop1_summary.get('monster_draw') or hand_ratings_flop1_summary.get('stronger_draw')):
            return True, 'BET', True

        
        # bot_run47_scenario5, I have nut straight with nut wrap with nut flush draw one flop and anything rated or weak on other flop
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and \
            (any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary) or flopped_something_weak_flop2) or \
           hand_ratings_flop2_summary.get('monster_draw') and hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and \
            (any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary) or flopped_something_weak_flop1):
            return True, 'BET', False

        # bot_run60_scenario1 nut straight (OPEN), and middle set on other flop -> GET IT IN.
        # If this is too aggro change it later, but I don't think it is...
        # (I was tempted to only get it in if on the boaord I have middle set it was one-toned, but not adding that for now)
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.flopped_what_set_flop2=='middle') or \
            (AMHOF.flopped_nut_straight_flop2 and AMHOF.flopped_what_set_flop1=='middle'):
            return True, 'BET', True

        # bot_run60_scenario6 flopped nut straight on closed straight one flop
        # other flop nothing completed, should call at least once, see if I can pick up
        # something on the turn with other flop!
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.nothing_completed_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return True, 'CALL', False
        
        # There are draw combis that will be covered if I don't hit anything above
        # Or SPR combis where if I have nut straight it gets it in
        # Hence why I am returning the first argument in this function.
        return False, 'blank', 'blank'


    def made_nuts_one_board_something_strong_ob_play(self, guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                     my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot):
        if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
            logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
            return 'BET', False
        if no_players_to_act_ahead_of_me <= 1:
            if not guy_to_right_bet_size:
                logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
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
                    logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                    return 'BET', False

    def something_made_with_weaker_draw_ob_play(self, guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot):
        """I play the same when I have something decent made one board and weaker draw on other,
        so worth having a separate function to avoid lots of duplicated code."""
        if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
            logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
            return 'BET', False
        if no_players_to_act_ahead_of_me <= 1:
            if not guy_to_right_bet_size:
                logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False
                else:
                    return 'FOLD', False
        else:
            if not guy_to_right_bet_size:
                logger.info(f'betting from inside function something_made_with_weaker_draw_ob_play')
                return 'BET', False  # not sure about this BET but go with it for now
            else:
                if has_it_been_three_bet:
                    return 'FOLD', False  # there are better spots
                else:
                    return 'CALL', False

    def analyse_action_on_flop(self, hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                               AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                               my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                               SPR_of_table_not_including_me, my_position, player_plaques, no_players_in_pot,
                               pot_size, total_pot_including_bets, am_i_in_position_to_bettor):
        """
        In this function, I analyse the strength of my hand and return the appropriate play.

        I split it up into 2 categories;

        1) flops that are completed and where my hand is somewhere nutted on non-completed flop
        (board_paired, flush_completed, flop_top_set_no_made_straight_flush, flopped_any_set_nut_flush_draw_flop)

        2) Both flops not completed, and I do not have nuts on either non-completed flops.
        These cover monster_draw, strong_draw, weak_draw, made_hand_but_pot_dominated.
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

        # higest_SPR_of_other_players_in_pot use this and my_SPR_before_betting to make better decisions
        # As opp's SPR could be < 1, not just my SPR.
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())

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
        danger_zone_spr = True if (4 <= my_SPR_before_any_betting > 1.5) or (4 >= higest_SPR_of_other_players_in_pot > 1.5) else False
        
        # TO DO: If my SPR is <= 1 on the flop, if I hit anything except for weak draw on either hand
        # and SPR <= 1, I should auto go all in on flop for sure.
        # N.B. just to note that if it is multi-way it can easily be SPR <= 1, but I think still
        # my hand rating is my hand rating regardless of however many in the pot.
        if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
            if any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary if rated != 'weak_draw') or \
                    any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary if rated != 'weak_draw'):
                logger.info(f'my_SPR_before_any_betting inside function looks like {my_SPR_before_any_betting}')
                logger.info(f'higest_SPR_of_other_players_in_pot inside function looks like {higest_SPR_of_other_players_in_pot}')
                return 'BET', False  # no need to check raise, just bet and get it in SPR too shallow
        
        # absolute nuts
        # N.B. Second argument returned is whether to check-raise
        if hand_ratings_flop1_summary.get('made_hand_wont_change') or hand_ratings_flop2_summary.get('made_hand_wont_change'):
            return 'BET', True  # should always check-raise imo, UNLESS action was more than raised on the flop, then just bet.

        # Don't change the below order of function for complete boards; the more 'complete' stuff should come first.
        # Because it definitely matters more in some sense.

        # Treat board pairing separately
        if AMHOF.is_board_paired_on_flop1 or AMHOF.is_board_paired_on_flop2:
            return self.board_paired_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                             AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                             my_SPR, my_SPR_before_any_betting, extra_information,
                                             flopped_something_weak_flop1, flopped_something_weak_flop2,
                                             has_it_been_three_bet, no_players_in_pot, am_i_in_position_to_bettor,
                                             higest_SPR_of_other_players_in_pot, danger_zone_spr,
                                             player_plaques, my_position)
        # Treat flush completing separately
        if AMHOF.is_flush_completed_on_flop1 or AMHOF.is_flush_completed_on_flop2:
            return self.flush_completed_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                my_SPR, my_SPR_before_any_betting, extra_information, has_it_been_three_bet,
                                                danger_zone_spr, no_players_in_pot, higest_SPR_of_other_players_in_pot)

        # Treat top set nothing completed separately
        if AMHOF.flopped_top_set_no_made_flush_straight_flop1 or AMHOF.flopped_top_set_no_made_flush_straight_flop2:
            return self.flopped_top_set_no_made_straight_or_flush(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                  AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                  my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                                                  higest_SPR_of_other_players_in_pot)
        
        # Treat nut flush draw with any set separately
        if AMHOF.flopped_any_set_nut_flush_draw_flop1 or AMHOF.flopped_any_set_nut_flush_draw_flop2:
            return self.flopped_any_set_nut_flush_draw_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                            AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                            my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                                            flopped_something_weak_flop1, flopped_something_weak_flop2,
                                                            higest_SPR_of_other_players_in_pot)

        # Treat nut straight separately
        if AMHOF.flopped_nut_straight_flop1 or AMHOF.flopped_nut_straight_flop2:
            combi_found, action_on_flop, three_bet = self.flopped_nut_straight_on_flop(hand_ratings_flop1_summary, hand_ratings_flop2_summary,
                                                                                       AMHOF, guy_to_right_bet_size, no_players_to_act_ahead_of_me,
                                                                                       my_SPR, my_SPR_before_any_betting, has_it_been_three_bet,
                                                                                       flopped_something_weak_flop1, flopped_something_weak_flop2,
                                                                                       higest_SPR_of_other_players_in_pot)
            if combi_found:
                return action_on_flop, three_bet

        
        ###############################
        # BELOW are all scenarios where nothing completed on BOTH flops
        ###############################

        """
        (R)!!! 
        KEEP IN MIND THE RULE ABOUT BETTING DRAWS OOP:
        # - if I am last to act I can be more aggro with draws. 
        # The less I am in position better to take a free card and get there THEN bet!!! 
        # Because with the former there is more fold equity.
        
        Also, in position, can call more profitably completed to OOP. Because when you call OOP,
        and you miss on the next street, or you have something mediocre made,
        if OPP bets again, you are guessing. Whereas if you are in position you can check down easier. 
        """
        
        # made_hand_unlikely_to_change + anything (except weak_draw, then call a BET or BET if checked to me)-> BET GET IT IN.
        if hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change'),
                                                                                   hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop2_summary.get('monster_draw')]):
            return 'BET', True
        if hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and any([hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change'),
                                                                                   hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                                                                                   hand_ratings_flop1_summary.get('monster_draw')]):
            return 'BET', True
        if (hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop2_summary.get('weak_draw')) or \
                (hand_ratings_flop2_summary.get('made_hand_unlikely_to_change') and hand_ratings_flop1_summary.get('weak_draw')):
            # if no_players_to_act_ahead_of_me <= 1:
            # I changed it to bet in any position after late_December_2024 'scenario6_nut_straight_closed_and_nut_wrap_plus_flush_draw_ob.mov'
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # made_nuts_but_likely_to_change + made_nuts_but_likely_to_change
        if hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change') and hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change'):
            return 'BET', True

        # made_nuts_but_likely_to_change + something strong
        if hand_ratings_flop1_summary.get('made_nuts_but_likely_to_change') and \
                any([hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_flop2_summary.get('strong_draw'),
                     hand_ratings_flop2_summary.get('monster_draw')]):
            self.made_nuts_one_board_something_strong_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                              my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot)
            # weak_draw other flop, consider separately as I wouldn't play as aggro as above, and would fold.
            if hand_ratings_flop2_summary.get('weak_draw'):
                self.something_made_with_weaker_draw_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                             my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot)
        if hand_ratings_flop2_summary.get('made_nuts_but_likely_to_change') and \
                any([hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'),
                     hand_ratings_flop1_summary.get('strong_draw'),
                     hand_ratings_flop1_summary.get('monster_draw')]):
            self.made_nuts_one_board_something_strong_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                              my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot)
            # weak_draw other flop, consider separately as I wouldn't play as aggro as above, and would fold.
            if hand_ratings_flop1_summary.get('weak_draw'):
                self.something_made_with_weaker_draw_ob_play(guy_to_right_bet_size, no_players_to_act_ahead_of_me, has_it_been_three_bet,
                                                             my_SPR_before_any_betting,higest_SPR_of_other_players_in_pot)

        ###############
        # Below covers combinations of 1) monster_draw 2) strong_draw 3) made_hand_but_pot_dominated 4) weak_draw
        ################

        # I am in position if no_players_to_act_ahead_of_me <= 1, also if am_i_in_position_to_bettor = True
        # N.B. am_i_in_position_to_bettor if True only if someone has bet and I am in position to them; it is False if no one bet.
        am_i_in_position = True if no_players_to_act_ahead_of_me <= 1 or am_i_in_position_to_bettor else False
        
        # monster_draw + monster_draw
        if hand_ratings_flop1_summary.get('monster_draw') and hand_ratings_flop2_summary.get('monster_draw'):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                # SPR very shallow, just get it in, my equity is more than enough
                return 'BET', False
            if am_i_in_position:
                if not guy_to_right_bet_size:  # betting here since I need to make the most of position, I can rep more hands if I bet earlier!
                    return 'BET', False
                else:
                    return 'CALL', False  # even three bets I would call and go with, with two monster draws
            else:
                if guy_to_right_bet_size:  # Check OOP, do not change this.
                    return 'CALL', False
                # can be more aggro later, lets take the free card even if checked to us
                # AIM here is to set up turn so I have a made hand one board and strong draw on other board.
                # or made hands both boards! - and it will be disguised since I checked flop
                # we are OOP so perfect set up for CR.

                # Or maybe bet monster/monster - too strong to check, even calling a 3-bet, I have equity for it!
                # bot_run13 - scenario9_AKQJ10_wrap_both_flops_both_rainbow_flop
                else:
                    return 'BET', False

        # Special case, middle set one board, and open-ended straight draw + flush draw other flop
        # Both top card on the flop are the same
        # bot_run23_flop_scenario1
        if AMHOF.flopped_middle_set_top_card_on_both_flops1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary]) or \
            AMHOF.flopped_middle_set_top_card_on_both_flops2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop2_summary]):
            # Cant consider 3-bets later? if I find I am dominated
            return 'BET', True

        # monster_draw + strong_draw / monster_draw + made_hand_but_pot_dominated / strong_draw + strong_draw
        if (hand_ratings_flop1_summary.get('monster_draw') and (hand_ratings_flop2_summary.get('strong_draw') or hand_ratings_flop2_summary.get('made_hand_but_pot_dominated'))) or\
                (hand_ratings_flop2_summary.get('monster_draw') and (hand_ratings_flop1_summary.get('strong_draw') or hand_ratings_flop1_summary.get('made_hand_but_pot_dominated'))) or\
                    (hand_ratings_flop1_summary.get('strong_draw') and (hand_ratings_flop2_summary.get('strong_draw'))):
            if am_i_in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if has_it_been_three_bet:
                        if my_SPR_before_any_betting >= 9 or higest_SPR_of_other_players_in_pot >= 9:
                            # THIS WAS A FOLD BEFORE, BUT
                            # See dec_X10_scenario1.5 scenario1_5_nut_wrap_rainbow_board_top_two_pairs_ob
                            # hand too strong to fold, SPR was lower than 9
                            # Another scenario - bot_run38_scenario5
                            return 'CALL', False
                    else:
                        # bot_run13 - scenario9_5_nut_wrap_both_flops_and_flush_draw_if_flush_draw_avail
                        return 'CALL', False  # calling just a bet
            else:
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    else:
                        if my_SPR_before_any_betting >= 9 or higest_SPR_of_other_players_in_pot >= 9:
                            # Not sure about this one if I am OOP
                            return 'CALL', False

        # bot_run47_scenario1, monster draw one flop, other flop open-ended straight with two over pairs on non-rainbow flop I don't have flush draw
        if (hand_ratings_flop1_summary.get(
                'monster_draw') and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flopped_two_overpairs_on_flop2) or \
                (hand_ratings_flop2_summary.get(
                    'monster_draw') and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_two_overpairs_on_flop1):
            return 'BET', True

        # bot_run47_scenario2 AKQJ10 nut wrap with second nut flush draw + something rated other flop
        # should bet in any position if not bet, and call BET or even 3-bet, but call any resistance don't get it in
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_second_nut_flush_draw_flop1 and any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary)) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_second_nut_flush_draw_flop2 and any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop1_summary)):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                # Consider folding to 3-bet? Someone with nut flush draw on first flop is crushing you
                if has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 10 and higest_SPR_of_other_players_in_pot >= 10:
                        return 'CALL', False
                else:
                    return 'CALL', False

        # monster_draw + low_SPR
        # dec_X10_scenario1.5 scenario1_5_nut_wrap_rainbow_board_top_two_pairs_ob
        # bot_run7 scenario3_nut_flush_draw_some_wrap_noth_completed_ob
        # late_December_2024 Scenario4; scenario4_monster_draw_nothing_ob_someone_bet_flop_SPR_4_above_call
        
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.nothing_completed_flop2) or \
                (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            # Don't want to play this aggressively, take free card and set up the turn with two draws,
            # by playing passively it also disguises the strength of your hand when you hit on turn.
            
            if not danger_zone_spr:
                if not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 4 and higest_SPR_of_other_players_in_pot >= 4:
                        return True, 'CALL', False

        
        # monster + weak / strong + weak / made_hand_but_pot_dominated + weak / made_hand_but_pot_dominated + made_hand_but_pot_dominated
        # strong + made_hand_but_pot_dominated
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
            # FOLDING TO ANY 3-BETS, my hadn is NOT nutted.
            
            # bot_run22 scenario2 top two pair above 10 no flush draw and non-nut straight + nut flush draw ob
            if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
                return 'BET', False
            # N.B. Folding to 3-bet in all circumstance (unless SPR is very low?) - this is not a big pot hand.
            if am_i_in_position:
                if not guy_to_right_bet_size:
                    # bot_run12_flop - scenario2_strong_draw_and_weak_draw_in_position_full_ring (bet below)
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    # Only continue OOP if you have chance of hitting nutted hand on the turn
                    # otherwise you are in the dark!
                    if hand_ratings_flop2_summary.get('monster_draw') or hand_ratings_flop1_summary.get('monster_draw'):
                        return 'CALL', False

        # monster + anything weak other flop, I am in position and it has just been bet; fold to a 3-bet
        # bot_run47_scenario3
        if (hand_ratings_flop2_summary.get('monster_draw') and flopped_something_weak_flop1) or \
                (hand_ratings_flop1_summary.get('monster_draw') and flopped_something_weak_flop2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # Below are specific cases I encountered when running bot or played myself that
        # aren't covered in above categorization.

        # From bot review 4, where the SPR of opponents are 1.5 or less.
        # Nut or second nut flush draw on both boards - equity too high and SPR too low to do anything but get it in.
        if (AMHOF.flopped_nut_flush_draw_flop1 or AMHOF.flopped_second_nut_flush_draw_flop1) and \
                (AMHOF.flopped_nut_flush_draw_flop2 or AMHOF.flopped_second_nut_flush_draw_flop2):
            if higest_SPR_of_other_players_in_pot <= 1.5 or my_SPR_before_any_betting <= 1.5:
                return 'BET', True
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me <= 1:
                    return 'BET', False
            else:
                if no_players_to_act_ahead_of_me <= 1:
                    # If SPR decent, better to call than to get it in, can still get away
                    # if the board pairs
                    return 'CALL', False

        # SPECIAL CASE - same nut flush draw on both boards;
        # bot_run7 scenario1_nut_flush_both_boards_nut_wrap_one_and_top_pair_ob
        # TODO: Check either SPR very low or high enough? >= 4 should be for both myself and opp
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
                if am_i_in_position:
                    if not guy_to_right_bet_size:
                        return True, 'BET', False
                    else:
                        if not has_it_been_three_bet and not danger_zone_spr:
                            return True, 'CALL', False
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run13 - scenario6_top_two_pair_dry_board_with_top_pair_ace_ob_one_toned_straight - checked
        if (AMHOF.dry_flop1 or AMHOF.flop1_one_toned) and (AMHOF.dry_flop2 or AMHOF.flop2_one_toned):
            # Top two pair one flop and other flop pair of ace
            # Or top two pair with an ace and any two pair ob
            if ((AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_top_two_pair_flop2) and
                ((14 in AMHOF.flop1_nums and 14 in self.num_list) or (14 in AMHOF.flop2_nums and 14 in self.num_list))) or \
            (((AMHOF.flopped_top_two_pair_flop1 and 14 in AMHOF.flop1_nums) and AMHOF.flopped_any_two_pair_flop2) or
                    (AMHOF.flopped_top_two_pair_flop2 and 14 in AMHOF.flop2_nums and AMHOF.flopped_any_two_pair_flop1)):
                if am_i_in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    # Not worth calling bet I think - my hands are super vulnerable; crushed by sets for example,
                    # This is a one and done type deal. And so being in position is of utmost importance.

        # bot_run7 scenario4_middle_set_straight_made_have_something_weak_ob - checked
        # bot_run12_flop - scenario3_top_set_on_straight_made_board_SPR_greater_than_four_last_to_act_facing_bet - checked
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.is_flush_draw_on_flop1 and AMHOF.flopped_what_set_flop1 in ('top', 'middle') and
            (AMHOF.nothing_completed_flop2 or flopped_something_weak_flop2 or any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary))) or \
           (AMHOF.is_straight_completed_on_flop2 and AMHOF.is_flush_draw_on_flop2 and AMHOF.flopped_what_set_flop2 in ('top', 'middle') and
            (AMHOF.nothing_completed_flop1 or flopped_something_weak_flop1 or any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary))):
            if am_i_in_position:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if my_SPR_before_any_betting >= 9 and higest_SPR_of_other_players_in_pot >= 9:  # see comments of test why SPR of 9.
                        return 'CALL', False
                else:
                    if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:  # don't change this
                        if ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                            # semi-bluffing, get ready to fold to any raises.
                            return 'BET', False

        # bot_run46 scenario4
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_backdoor_wrap_on_flop1 and any(hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary)) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_backdoor_wrap_on_flop2 and any(hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary)):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # SEMI-BLUFF
        # if I have monster draw one board and other board flush completed, checked to me in IP -> BET
        # One thing, I wouldn't want to do this if SPR was too low! (I think)
        # Just bet for now and see what happens, worst thing I have monster draw on OB
        # bot_run22 scenario7.5 monster draw one flop and other flop straight completed check to me
        if (AMHOF.is_straight_completed_on_flop1 and hand_ratings_flop2_summary.get('monster_draw')) or \
            (AMHOF.is_straight_completed_on_flop2 and hand_ratings_flop1_summary.get('monster_draw')):
            if no_players_to_act_ahead_of_me <= 1 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run23_scenario4 nut straight one board nothing completed other and I don't have much
        # This is a semi-bluff, fold to any resistance
        if hand_ratings_flop1_summary.get('made_hand_unlikely_to_change') or hand_ratings_flop2_summary.get('made_hand_unlikely_to_change'):
            if no_players_to_act_ahead_of_me <= 1 and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run35_scenario2 nut wrap on rainbow flop and top pair on dry flop
        if (hand_ratings_flop1_summary.get('monster_draw') and AMHOF.flopped_top_pair_on_dry_flop2) or \
            (hand_ratings_flop2_summary.get('monster_draw') and AMHOF.flopped_top_pair_on_dry_flop1):
            if no_players_to_act_ahead_of_me <= 1:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run35_scenario3 nut flush draw one flop other flop not completed at least one called to bet, high SPR
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting >= 9 and higest_SPR_of_other_players_in_pot >= 9:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if (total_pot_including_bets >= pot_size * 3) or no_players_to_act_ahead_of_me >= 3:  # at least one called to the bet
                        return 'CALL', False
        # bot_run63_scenario4 similar to above but someone bet, it is my turn to act and lots of players behind me who checked or are yet to act
        # IDENTICAL TO THE ABOVE bot_run35, but here I also have top two pair, and so I am lowering threshold of SPR to >= 4,
        # since I have more outs!
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_flop2 and AMHOF.nothing_completed_flop1):
            if my_SPR_before_any_betting >= 4 and higest_SPR_of_other_players_in_pot >= 4:
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if (total_pot_including_bets >= pot_size * 3) or no_players_to_act_ahead_of_me >= 3:  # at least one called to the bet
                        return 'CALL', False

        # bot_run41_scenario4 AK top two pair with nut flush draw, I am OOP, but highest SPR <= 5
        if my_SPR_before_any_betting <= 5 or higest_SPR_of_other_players_in_pot <= 5:
            if (AMHOF.flopped_nut_flush_draw_flop1 and (AMHOF.flopped_top_two_pair_AK_flop1 or AMHOF.flopped_top_two_pair_AQ_flop1) and
                    AMHOF.nothing_completed_flop2) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and (AMHOF.flopped_top_two_pair_AK_flop2 or AMHOF.flopped_top_two_pair_AQ_flop2) and
                 AMHOF.nothing_completed_flop1):
                # FOLD to three-bet.
                if not guy_to_right_bet_size:
                    return 'BET', False
        
        # bot_run42_scenario8 I have set on one board and this set card
        # is one of the straight completing card on the other flop which is a CLOSED straight.
        # This is a SEMI-bluff.
        if not guy_to_right_bet_size:
            if AMHOF.flopped_set_flop1_completing_closed_straight_flop2 or AMHOF.flopped_set_flop2_completing_closed_straight_flop1:
                if ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                    return 'BET', False

        # bot_run42_scenario13_nut_flush_draw different suit on flops with an overpair of aces
        if AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1 and AMHOF.nothing_completed_flop2:
            if self.num_list.count(14) == 2:
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # I have 44% equity on both flops if I assume that my aces are good if I hit a set.
                    # SO even if 3-bet I would call.
                    return 'CALL', False
        
        # bot_run42_scenario5 nut wrap draw with backdoor nut flush draw one flop, other flop anything
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_backdoor_nut_flush_draw_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_backdoor_nut_flush_draw_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                if my_SPR_before_any_betting >= 10 and higest_SPR_of_other_players_in_pot >= 10:
                    return 'CALL', False

        # bot_run46 nut wrap any flop one flop, top two pair (or set) with nut_straight draw and flush draw
        if (AMHOF.flopped_nut_wrap_on_any_flop1 and (AMHOF.flopped_top_two_pair_flop2 or AMHOF.flopped_what_set_flop2) and AMHOF.flopped_nut_straight_draw_flop2 and AMHOF.flopped_any_flush_draw_flop2) or \
                (AMHOF.flopped_nut_wrap_on_any_flop2 and (AMHOF.flopped_top_two_pair_flop1 or AMHOF.flopped_what_set_flop1) and AMHOF.flopped_nut_straight_draw_flop1 and AMHOF.flopped_any_flush_draw_flop1):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
            if not guy_to_right_bet_size:
                return 'BET', False

        # bot_run46 scenario5
        if (AMHOF.flopped_nut_straight_flop1 and AMHOF.open_or_closed_straight_flop1=='C' and AMHOF.flopped_nut_flush_draw_above_ten_flop1 and any([hand_ratings_flop2_summary[rated] for rated in hand_ratings_flop2_summary])) or \
                (AMHOF.flopped_nut_straight_flop2 and AMHOF.open_or_closed_straight_flop2 == 'C' and AMHOF.flopped_nut_flush_draw_above_ten_flop2 and any([hand_ratings_flop1_summary[rated] for rated in hand_ratings_flop1_summary])):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                return 'CALL', False

        # bot_run47_scenario6 flopped some straight with nut flush draw, I have two blockers to nut straight and one on the other flop
        # On other flop I have top set on straight completed board.
        # on other flop could also add
        if (AMHOF.flopped_set_flop1_completing_closed_straight_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_some_straight_flop2) or \
                (AMHOF.flopped_set_flop2_completing_closed_straight_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_some_straight_flop1):
            return 'BET', True

        # Inspo from bot_run47 scenario 6; if I have top set one flop and nut flush draw other flop and straight completed
        # on both flops, I should call a BET, but FOLD to 3-bet.
        # In fact can generalise to any flop; not just ones where straight completed.
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_what_set_flop2 =='top') or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_what_set_flop1 == 'top'):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run63_scenario8 nut flush draw on straight completed (or nothing completed) flop.
        # Other flop I have top two pair one-toned flop. Checked to me in position -> BET
        if (AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.flopped_top_two_pair_flop2 and not AMHOF.flop2_two_toned) or \
                (AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.flopped_top_two_pair_flop1 and not AMHOF.flop1_two_toned):
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me <= 1:
                    return 'BET', False

        # SEMI-BLUFF
        # bot_run81 scenario2 nut flush draw on straight completed flop and other flop not completed
        # checked to me in position, <= 3 players in pot -> BET
        if (AMHOF.is_straight_completed_on_flop1 and AMHOF.flopped_nut_flush_draw_flop1 and AMHOF.nothing_completed_flop2) or \
            (AMHOF.is_straight_completed_on_flop2 and AMHOF.flopped_nut_flush_draw_flop2 and AMHOF.nothing_completed_flop1):
            if no_players_to_act_ahead_of_me == 0 and no_players_in_pot <= 3:
                if not guy_to_right_bet_size and ((higest_SPR_of_other_players_in_pot >= 3 and my_SPR_before_any_betting >= 3) or (higest_SPR_of_other_players_in_pot <= 1 and my_SPR_before_any_betting <= 1)):
                    return 'BET', False

        # bot_run91 scenario1 nut wrap on both flops one rainbow other flush draw where I have baby flush dra
        # I am OOP with full ring table
        if (AMHOF.flopped_nut_wrap_on_rainbow_flop1 and (AMHOF.flopped_nut_wrap_on_rainbow_flop2 or (AMHOF.flopped_nut_wrap_on_any_flop2 and AMHOF.flopped_any_flush_draw_flop2))) or \
                (AMHOF.flopped_nut_wrap_on_rainbow_flop2 and (AMHOF.flopped_nut_wrap_on_rainbow_flop1 or (AMHOF.flopped_nut_wrap_on_any_flop1 and AMHOF.flopped_any_flush_draw_flop1))):
            if not guy_to_right_bet_size:
                return 'BET', False
            else:
                if not has_it_been_three_bet:
                    return 'CALL', False

        # check folding, hand not strong enough
        if not guy_to_right_bet_size:
            print('# everyone checked behind me, so I am checking')
            logger.info('# everyone checked behind me, so I am checking')
            return 'CALL', False
        else:
            print('# someone bet, my hand is not strong enough to continue')
            logger.info('# someone bet, my hand is not strong enough to continue')
            print(f'player_plaques looks like {player_plaques}')
            return 'FOLD', False

    #     Reminder for CHECK-RAISING ON THE FLOP**:
    #     SPR CONSIDERATIONS
    #     1. An SPR of 12x the pot on the flop means if you bet pot on each street all the money can go in by the river.
    #     2. An SPR of 27x the pot on the flop, if I go for a check raise on the flop, and bet the pot on every subsequent
    #        street, I can get all the money in by the river.
    #        Anything inbetween also falls in category 2. of course; 2. is like the upper end, meaning anything
    #        above 27x won't go in by the river.
