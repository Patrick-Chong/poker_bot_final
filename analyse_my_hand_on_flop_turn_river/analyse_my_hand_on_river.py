from analyse_my_hand_on_flop_turn_river.fill_my_hand_on_river import FillMyHandOnRiver

import logging


logging.basicConfig(filename='test2.txt',
                    filemode='a',
                    format='%(levelname)s: %(message)s',
                    level=logging.INFO)


class AnalyseRiverDecision(FillMyHandOnRiver):

    def __init__(self, guy_to_right_bet_size, pot_size, num_list, suit_list, river1, river2, AMHOF, AMHOT, AMHOR):
        FillMyHandOnRiver.__init__(self, num_list, suit_list, river1, river2, AMHOT, AMHOF)
        self.num_list = num_list
        self.suit_list = suit_list
        self.pot_size = pot_size

        # Non-obvious straight completed
        self.not_obvious_straight_completed_on_river_gen = self.not_obvious_straight_completed_on_river(AMHOF, AMHOT, AMHOR)
        self.not_obvious_straight_completed_on_river1 = self.not_obvious_straight_completed_on_river_gen[0]
        self.not_obvious_straight_completed_on_river2 = self.not_obvious_straight_completed_on_river_gen[1]

        # Something completed on river that was not there on turn helper
        # Will include flush, board pair or straight
        self.something_completed_on_river_gen = self.something_completed_on_river(AMHOT, AMHOR)
        self.something_completed_on_river1 = self.something_completed_on_river_gen[0]
        self.something_completed_on_river2 = self.something_completed_on_river_gen[1]

        # bot_run97_scenario1
        self.nut_straight_on_board_paired_river_gen = self.nut_straight_on_board_paired_river()
        self.nut_straight_on_board_paired_river1 = self.nut_straight_on_board_paired_river_gen[0]
        self.nut_straight_on_board_paired_river2 = self.nut_straight_on_board_paired_river_gen[1]

        # bot_run97_scenario1
        self.flush_on_board_paired_river_gen = self.flush_on_board_paired_river()
        self.flush_on_board_paired_river1 = self.flush_on_board_paired_river_gen[0]
        self.flush_on_board_paired_river2 = self.flush_on_board_paired_river_gen[1]

    def not_obvious_straight_completed_on_river(self, AMHOF, AMHOT, AMHOR):
        """
        To decide if a non-obvious straight completed, we need to look at what straight draws there were on the turn.
        (SCENARIO 1)
        One example was 14 9 8 3 on turn and 2 completed straight on river. Defo non-obvious one.

        (SCENARIO 2 )
        Other was 13 11 8 6 on turn, and 7 completed straight on river. Again not obvious one.
        This is where there were two straight draws on the turn, and the
        NOT SURE ABOUT THIS ONE - BECAUSE IF THE STRAIGHT DRAW WAS THERE ON THE TURN, MORE LIKELY THIS IS WHAT THEY ARE GOING FOR??

        Anyway, let's say two straight draws on turn, and the lower one has a one gapper, e.g. 8 6.
        And the 7 comes in; then this is non-obvious straight completing.

        (SCENARIO 3)
        On the turn it was 13 12 6 5, and 3 hit on the river.
        Crucially there should be two straight draws, and on the lower one, the card two below the lowest card hit on the river.

        (SCENARIO 4)
        On the turn there is a two gapper as the two bigger cards, e.g. 13, 10, 7, 3.
        And on the river either 11 or 12 hit.
        The obvious straight draws are 12 11 so 14 or 9 complete them.

        # TODO: DEFINITELY WORTH CHECKING THAT THE STRAIGHTS ON THE RIVER ARE NOTTTT THE SAME BECAUSE IT COULD BE DISASTER THEN.

        Should we consider the flop too though? Nah for not just turn.
        Or count how many straights missed?
        """
        not_obvious_straight_completed_on_river1 = False
        not_obvious_straight_completed_on_river2 = False
        # SCENARIO 1 when there is A and another low card, and two other cards that make the straight draw like 8 10
        # and a low card hits on the river to complete the straight.
        # river1
        if not AMHOT.did_straight_complete_on_turn1 and not AMHOR.did_board_pair_on_river1:
            # checking river card completed the A 5 4 3 2 straight
            if sum(num in AMHOT.turn1_nums for num in [14, 5, 4, 3, 2]) == 2 and sum(num in AMHOR.river1_nums for num in [14, 5, 4, 3, 2]) == 3:
                if AMHOT.turn1_nums[1] - AMHOT.turn1_nums[2] in (1, 2, 3):  # checks there was another straight draw avail on turn
                    if AMHOR.river1_nums[2] - AMHOR.river1_nums[3] > 3:  # Guarantees that the river card did not complete another straight other than A 5 4 3 2
                        not_obvious_straight_completed_on_river1 = True
        # river2
        if not AMHOT.did_straight_complete_on_turn2 and not AMHOR.did_board_pair_on_river2:
            # checking river card completed the A 5 4 3 2 straight
            if sum(num in AMHOT.turn2_nums for num in [14, 5, 4, 3, 2]) == 2 and sum(num in AMHOR.river2_nums for num in [14, 5, 4, 3, 2]) == 3:
                if AMHOT.turn2_nums[1] - AMHOT.turn2_nums[2] in (1, 2, 3):  # checks there was another straight draw avail on turn
                    if AMHOR.river2_nums[2] - AMHOR.river2_nums[3] > 3:  # Guarantees that the river card did not complete another straight other than A 5 4 3 2
                        not_obvious_straight_completed_on_river2 = True

        # SCENARIO 2 there are two straight draws on the turn, and the second one has a one gapper like 8 6
        # and the 7 comes in on the river to complete the straight.
        # river 1
        if not AMHOT.did_straight_complete_on_turn1 and not AMHOR.did_board_pair_on_river1:
            if AMHOT.turn1_nums[0] - AMHOT.turn1_nums[1] in (1, 2, 3) and AMHOT.turn1_nums[2] - AMHOT.turn1_nums[3] == 2:
                # Check the river card did not complete two straights
                if AMHOR.river1_nums[0] - AMHOR.river1_nums[2] > 4:
                    # check the river card completed straight on second straight draw and is the middle card
                    if AMHOR.river1_nums[3] == AMHOR.river1_nums[2] -1:
                        not_obvious_straight_completed_on_river1 = True
        # river 2
        if not AMHOT.did_straight_complete_on_turn1 and not AMHOR.did_board_pair_on_river1:
            if AMHOT.turn2_nums[0] - AMHOT.turn2_nums[1] in (1, 2, 3) and AMHOT.turn2_nums[2] - AMHOT.turn2_nums[3] == 2:
                # Check the river card did not complete two straights
                if AMHOR.river2_nums[0] - AMHOR.river2_nums[2] > 4:
                    # check the river card completed straight on second straight draw and is the middle card
                    if AMHOR.river2_nums[3] == AMHOR.river2_nums[2] - 1:
                        not_obvious_straight_completed_on_river2 = True

        # SCENARIO 3
        # river 1
        if not AMHOT.did_straight_complete_on_turn1 and not AMHOR.did_board_pair_on_river1:
            if AMHOT.turn1_nums[0] - AMHOT.turn1_nums[1] in (1, 2, 3) and AMHOT.turn1_nums[2] - AMHOT.turn1_nums[3] == 1:
                if AMHOR.river1_nums[4] == AMHOR.river1_nums[3] - 2:
                    not_obvious_straight_completed_on_river1 = True
        # river 2
        if not AMHOT.did_straight_complete_on_turn2 and not AMHOR.did_board_pair_on_river2:
            if AMHOT.turn2_nums[0] - AMHOT.turn2_nums[1] in (1, 2, 3) and AMHOT.turn2_nums[2] - \
                    AMHOT.turn2_nums[3] == 1:
                if AMHOR.river2_nums[4] == AMHOR.river2_nums[3] - 2:
                    not_obvious_straight_completed_on_river2 = True

        # SCENARIO 4
        # river1
        if not AMHOT.did_straight_complete_on_turn1 and not AMHOR.did_board_pair_on_river1:
            if AMHOT.turn1_nums[0] - AMHOT.turn1_nums[1] == 3 and AMHOT.turn1_nums[2] - AMHOT.turn1_nums[3] >= 3:
                if AMHOR.river1_nums[1] in (AMHOT.turn1_nums[0]-1, AMHOT.turn1_nums[0]-2):
                    not_obvious_straight_completed_on_river1 = True
        # river2
        if not AMHOT.did_straight_complete_on_turn2 and not AMHOR.did_board_pair_on_river2:
            if AMHOT.turn2_nums[0] - AMHOT.turn2_nums[1] == 3 and AMHOT.turn2_nums[2] - AMHOT.turn2_nums[3] >= 3:
                if AMHOR.river2_nums[1] in (AMHOT.turn2_nums[0]-1, AMHOT.turn2_nums[0]-2):
                    not_obvious_straight_completed_on_river1 = True
        return not_obvious_straight_completed_on_river1, not_obvious_straight_completed_on_river2

    def something_completed_on_river(self, AMHOT, AMHOR):
        """Will return True if flush completed or board paired or straight completed on river that
        was NOT there on the turn. If it was there on the turn this would not return True."""
        something_completed_on_river1 = False
        something_completed_on_river2 = False

        if (not AMHOT.did_flush_completed_on_turn1 and AMHOR.did_flush_completed_on_river1) or (not AMHOT.did_board_pair_on_turn1 and AMHOR.did_board_pair_on_river1) or \
                (not AMHOT.did_flush_completed_on_turn1 and not AMHOT.did_board_pair_on_turn1 and not AMHOT.did_straight_complete_on_turn1 and AMHOR.did_straight_complete_on_river1):
            something_completed_on_river1 = True
        if (not AMHOT.did_flush_completed_on_turn2 and AMHOR.did_flush_completed_on_river2) or (not AMHOT.did_board_pair_on_turn2 and AMHOR.did_board_pair_on_river2) or \
                (not AMHOT.did_flush_completed_on_turn2 and not AMHOT.did_board_pair_on_turn2 and not AMHOT.did_straight_complete_on_turn2 and AMHOR.did_straight_complete_on_river2):
            something_completed_on_river2 = True
        return something_completed_on_river1, something_completed_on_river2

    def nut_straight_on_board_paired_river(self):
        """Returns True if I have nut straight on a board paired on river, flush NOT completed"""
        nut_straight_on_board_paired_river1 = False
        nut_straight_on_board_paired_river2 = False
        if self.two_card_combi_completing_straight_on_river1:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river1[0]):
                nut_straight_on_board_paired_river1 = True
        if self.two_card_combi_completing_straight_on_river2:
            if all(card in self.num_list for card in self.two_card_combi_completing_straight_on_river2[0]):
                nut_straight_on_board_paired_river2 = True
        nut_straight_on_board_paired_river1 = False if not self.did_board_pair_on_river1 else nut_straight_on_board_paired_river1
        nut_straight_on_board_paired_river2 = False if not self.did_board_pair_on_river2 else nut_straight_on_board_paired_river2
        return nut_straight_on_board_paired_river1, nut_straight_on_board_paired_river2

    def flush_on_board_paired_river(self):
        flush_on_board_paired_river1 = False
        flush_on_board_paired_river2 = False
        my_hand = list(zip(self.num_list, self.suit_list))
        if self.nut_flush_nums_river1 and self.did_board_pair_on_river1:
            if self.suit_list.count(self.nut_flush_suit_river1) >= 2:
                if (self.nut_flush_nums_river1, self.nut_flush_suit_river1) in my_hand:
                    flush_on_board_paired_river1 = True
        if self.nut_flush_nums_river2 and self.did_board_pair_on_river2:
            if self.suit_list.count(self.nut_flush_suit_river2) >= 2:
                if (self.nut_flush_nums_river2, self.nut_flush_suit_river2) in my_hand:
                    flush_on_board_paired_river2 = True
        return flush_on_board_paired_river1, flush_on_board_paired_river2

    def board_paired_on_river_play(self, AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                   guy_to_right_bet_size, extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                   highest_SPR_of_other_players_in_pot, my_SPR_before_any_betting, no_players_in_pot,
                                   am_i_in_position_to_bettor, lowest_SPR_of_other_players_in_pot, higest_SPR_of_other_players_in_pot,
                                   SPR_of_table_not_including_me, in_position, chips_detection,
                                   lowest_spr_of_bettors_and_callers=None, highest_spr_of_bettors_and_callers=None):

        # Any decent house that I have on either rivers, if SPR <= 1, then get it in
        # bot_run70 scenario1 if I was aggressor on turn (had nut house with overhouse avail) and have nut house with overhouse avail still on river
        if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
            if AMHOR.did_i_river_quads_or_house_on_river1 in ('nut_house_with_overhouse_avail', 'nut_house', 'overhouse') or AMHOR.did_i_river_quads_or_house_on_river2 in ('nut_house_with_overhouse_avail', 'nut_house', 'overhouse'):
                return 'BET', False

        # new_bot_run16_scenario11
        # Someone BET on flop who I was IP to, and I called
        # on the turn one of the turns paired and I had nut house with overhouse avail, and it was checked around
        # On the river, some other guy bet (not guy on flop), and his SPR was around 1.1/1.2. I should call.
        # If it is the guy who BET on flop who bet, I would fold
        if extra_information.get('checked_on_turn') and extra_information.get('opp_bet_on_flop'):
            if not chips_detection.get('pos_of_bettor_on_flop'):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    if highest_spr_of_bettors_and_callers <= 1.5:
                        if (AMHOR.did_i_river_quads_or_house_on_river1 == 'nut_house_with_overhouse_avail' and not AMHOT.is_board_paired_on_flop1) or \
                                (AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' and not AMHOF.is_board_paired_on_flop2):
                            return 'CALL', False

        # dr18_scenario2 I have nut flush -> BET
        if AMHOR.did_i_river_flush_on_river1 == 'nut' or AMHOR.did_i_river_flush_on_river2 == 'nut':
            return 'BET', False

        # Overhouse - don't go all in unless something strong on other river OR I have the nut overhouse, so only losing to quads; this would be an acceptable cooler.
        # N.B. Because there could be another overhouse bigger than mine!
        if AMHOR.did_i_river_quads_or_house_on_river1 == 'overhouse' or AMHOR.did_i_river_quads_or_house_on_river2 == 'overhouse':
            return self.overhouse_on_river_play(AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                guy_to_right_bet_size, extra_information, has_it_been_three_bet,
                                                highest_SPR_of_other_players_in_pot, my_SPR_before_any_betting,
                                                no_players_to_act_ahead_of_me)

        # If I make some house on the river that was not there on turn, and I am IP, checked to me -> BET
        if (AMHOR.did_i_river_quads_or_house_on_river1 and not AMHOT.did_board_pair_on_turn1) or \
                (AMHOR.did_i_river_quads_or_house_on_river2 and not AMHOT.did_board_pair_on_turn2):
            # TODO: reconsider, risky, I prefer playing equity, so make it strict; I am last to act and no one bet on flop
            # OR heads up, and opp bet on flop and checked on turn and SPR permits, otherwise I have showdown.
            # I am IP
            if no_players_to_act_ahead_of_me == 0 and extra_information.get('checked_on_flop'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        if AMHOR.did_i_river_quads_or_house_on_river1 in ('nut_house_with_overhouse_avail', 'nut_house', 'overhouse'):
                            return 'CALL', False
            if no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0 and extra_information.get('opp_bet_on_turn'):
                if not guy_to_right_bet_size and my_SPR_before_any_betting >= 2.5 and highest_SPR_of_other_players_in_pot >= 2.5:
                    # I would fold to a raise unless i have something recent on other river?
                    # TODO: consider what i have on other river
                    return 'BET', False
            # I am OOP
            # For smaller/non-nutted houses better to check-call OOP
            else:
                if extra_information.get('checked_on_turn') or extra_information.get('i_bet_on_turn'):
                    if AMHOR.did_i_river_quads_or_house_on_river1 in ('nut_house_with_overhouse_avail', 'nut_house', 'overhouse'):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                return 'CALL', False
                            # TODO: not sure about the below any other houses- I think fold to 3-bet but maybe not if I have something
                            # strong made on other turn, and I am last to act, and only two people in pot.
                            else:
                                if (AMHOR.did_i_river_quads_or_house_on_river1 and any(hand_ratings_river2_summary[rated] for rated in hand_ratings_river2_summary)) or \
                                        (AMHOR.did_i_river_quads_or_house_on_river2 and any(hand_ratings_river1_summary[rated] for rated in hand_ratings_river1_summary)):
                                    if no_players_in_pot == 2:
                                        # TODO: THIS MUST MEAN I BET AND SOMEONE RAISED! NO OTHER WAY IT CAN BE HERE?
                                        # TODO: come back to this scenario
                                        return 'CALL', False

        # DO NOT move further down or other scenairo will hit before this one
        # snips_scenario6; hit nut straight on turn, and was aggressor in position.
        # on river I hit some house; there was a closed house already on other turn.
        if extra_information.get('i_bet_on_turn') and in_position:
            if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and AMHOR.did_i_river_quads_or_house_on_river2 and AMHOT.did_board_pair_on_turn2) or \
                    (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and AMHOR.did_i_river_quads_or_house_on_river1 and AMHOT.did_board_pair_on_turn1):
                if no_players_in_pot == 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:  # I want to raise, give how it was played
                            return 'BET', False
                        else:
                            return 'CALL', False
                else:
                    if in_position:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                return 'CALL', False

        # bot_run47_scenario7
        # If on one TURN flush completed and nothing completed on other board and opp bets
        # on river board pairs on flush completed board and opp bets again and I hit some house -> CALL!
        # his line doesn't make sense
        if (AMHOT.did_flush_completed_on_turn1 and AMHOT.nothing_completed_turn2 and AMHOR.did_i_river_quads_or_house_on_river1) or \
                (AMHOT.did_flush_completed_on_turn2 and AMHOT.nothing_completed_turn1 and AMHOR.did_i_river_quads_or_house_on_river2):
            # if no_players_to_act_ahead_of_me == 0 or (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot <= 3) or am_i_in_position_to_bettor:
            # DON't think I need to consider position in this case, even if I am OOP to bettor if he bets and it hasn't been 3-bet I want to call
            if guy_to_right_bet_size and not has_it_been_three_bet and extra_information.get('opp_bet_on_turn'):
                return 'CALL', False

        # bot_run47_scenario7
        # Similar to above but any house I hit on river that wasn't there on turn and other river I have something decent.
        # This is dangerous because other guy could have been betting with top set that paired on the river
        # so I want to have backup on the other river to be able to call down
        # TODO: note that the house is not nutted so be careful, only BET in position otherwise take showdown; consider only betting short-handed
        if (not AMHOT.did_board_pair_on_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 and
            (AMHOR.did_i_river_set_on_river2 and (self.not_obvious_straight_completed_on_river2 or AMHOR.nothing_completed_river2) or
            AMHOR.did_i_river_straight_on_river2 or AMHOR.rivered_top_two_pair_nothing_complete_river2)) or \
            (not AMHOT.did_board_pair_on_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 and
             (AMHOR.did_i_river_set_on_river1 and (self.not_obvious_straight_completed_on_river1 or AMHOR.nothing_completed_river1) or
              AMHOR.did_i_river_straight_on_river1 or AMHOR.rivered_top_two_pair_nothing_complete_river1)):
            if highest_SPR_of_other_players_in_pot <= 1 or my_SPR_before_any_betting <= 1:
                return 'BET', False
            if not extra_information.get('opp_bet_on_turn'):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # bot_run75_scenario1
        # I was aggressor on turn with second nut house, which wasn't there on the flop.
        # other river weird straight completed on the river and I have second nut straight
        # even if other river nothing completed or anything completed, I would BET, and CALL any raise.
        # The way it's played my second nut house is most likely good, enough to BET for sure
        if extra_information.get('i_bet_on_turn'):
            # river1
            if not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn1 and AMHOR.rivered_second_nut_house_with_one_overhouse_avail_river1 and \
                    (AMHOR.nothing_completed_river2 or AMHOR.did_i_river_straight_on_river2):
                if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or no_players_in_pot == 2:
                    # N.B. my hand is not nutted, better only to BET in position, or heads up I reckon is fine too
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False
                    # Difference between this and above is that on river2 flush could have completed or board could have paired!
                    # Come back later, not sure about bet/raising without the nuts
                    # if not AMHOF.is_board_paired_on_flop1 and AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2:
                    #     return 'BET', False
            # river2
            if not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2 and AMHOR.rivered_second_nut_house_with_one_overhouse_avail_river2 and \
                    (AMHOR.nothing_completed_river1 or AMHOR.did_i_river_straight_on_river1):
                # N.B. my hand is not nutted, better only to BET in position, or heads up I reckon is fine too
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                # Difference between this and above is that on river2 flush could have completed or board could have paired!
                # if not AMHOF.is_board_paired_on_flop2 and AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2:
                #     return 'BET', False

        # new_bot_run16_scenario5; was bet on flop no board paired
        # on turn one of the board paired checked to me I am last to act
        # on river other board paired, where I made second nut house with overhouse avail
        # checked to me again -> BET.
        if extra_information.get('opp_bet_on_flop'):
            if (AMHOT.did_board_pair_on_turn2 and not AMHOT.did_board_pair_on_turn1) or (AMHOT.did_board_pair_on_turn1 and not AMHOT.did_board_pair_on_turn2):
                if extra_information.get('checked_on_turn'):
                    if (AMHOR.rivered_second_nut_house_with_overhouse_avail_river1 and AMHOR.did_board_pair_on_river2) or \
                            (AMHOR.rivered_second_nut_house_with_overhouse_avail_river2 and AMHOR.did_board_pair_on_river1):
                        if no_players_to_act_ahead_of_me == 0:
                            if not guy_to_right_bet_size:
                                return 'BET', False

        # bot_run82_scenario2 I was aggressor on turn I have nut house with overhouse avail one river
        # other river I have something rated.
        # if opponent BET I should call
        # TODO: perhaps only call if heads up? or if there are no callers between the person who BET and myself
        if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
            if (AMHOR.did_i_river_quads_or_house_on_river1=='nut_house_with_overhouse_avail' and any(hand_ratings_river2_summary[rated] for rated in hand_ratings_river2_summary)) or \
                (AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' and any(hand_ratings_river1_summary[rated] for rated in hand_ratings_river1_summary)):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                else:
                    if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                            no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                        return 'BET', False

        # dr18_scenario1 I hit nut house with overhouse avail one river, turn wasn't paired
        # Other turn doesn't really matter but I had nut flush on turn but board paired on river
        # Someone bet but not 3-bet, I should for sure call
        if (AMHOR.did_i_river_quads_or_house_on_river1=='nut_house_with_overhouse_avail' and not AMHOT.did_board_pair_on_turn1) or \
                (AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' and not AMHOT.did_board_pair_on_turn2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False

        # bot_run91 scenario4 hit some house on turn, it was checked around and I am in position on river
        # someone bet but not three bet, should call.
        if extra_information.get('checked_on_turn'):
            if (AMHOR.did_i_river_quads_or_house_on_river1=='some_house'  and AMHOT.turned_weak_house_turn1) or \
                    (AMHOR.did_i_river_quads_or_house_on_river2 == 'some_house' and AMHOT.turned_weak_house_turn2):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                            return 'CALL', False
                else:
                    # Checked on turn and river and I am last to act on river -> BET for sure
                    if no_players_to_act_ahead_of_me == 0:
                        return 'BET', False

        # bot_run97_scenario1 examples of me having nut flush on board paired river1
        # and nut straight on board paired river2
        if (self.nut_straight_on_board_paired_river1 and self.flush_on_board_paired_river2) or \
                (self.nut_straight_on_board_paired_river2 and self.flush_on_board_paired_river1) or \
                    (self.nut_straight_on_board_paired_river1 and self.nut_straight_on_board_paired_river2) or \
                        (self.flush_on_board_paired_river2 and self.flush_on_board_paired_river1):
            if no_players_to_act_ahead_of_me == 0:
                if not guy_to_right_bet_size:
                    return 'BET', False
            if no_players_in_pot == 2:
                if my_SPR_before_any_betting >= 3 and higest_SPR_of_other_players_in_pot >= 3:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run110_scenario1 checked on turn or I bet, one turn nothing completed other straight completed
        # board paired on non-completed turn, and non-obv straight completed on other board, and I have nut or second nut straight
        # I am heads up with someone
        # Should bet if checked to me or BET out if OOP.
        # If I have weaker straight, then only BET if I am IP and checked to me
        # fold to any resistance
        if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn') and no_players_in_pot == 2:
            if (AMHOT.nothing_completed_turn1 and AMHOR.did_board_pair_on_river1 and (self.rivered_second_nut_straight_river2 or AMHOR.did_i_river_straight_on_river2=='nut_straight')) or \
                    (AMHOT.nothing_completed_turn2 and AMHOR.did_board_pair_on_river2 and (self.rivered_second_nut_straight_river1 or AMHOR.did_i_river_straight_on_river1=='nut_straight')):
                if not guy_to_right_bet_size:
                    if my_SPR_before_any_betting >= 2.5 and highest_SPR_of_other_players_in_pot >= 2.5:
                        # SEMI bluffing
                        return 'BET', False
            # As per comments above, if I have a weaker straight, then only bet if it has been checked to me IP
            if AMHOT.nothing_completed_turn1 and AMHOR.did_board_pair_on_river1 and AMHOR.did_i_river_straight_on_river2 or \
                    AMHOT.nothing_completed_turn2 and AMHOR.did_board_pair_on_river2 and AMHOR.did_i_river_straight_on_river1:
                if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run120_scenario1 I hit nut straight one river and other turn board paired on river and I have some house
        # I was aggressor on prev street -> SHOULD GET IT IN.
        # I am writing out the three scenarios I described in the test function
        # N.B. if multi-way I prefer calling a BET than raising, as my house is not nutted.
        # snips_scenario4; I was aggressor on turn with any house, on river I hit nut straight on other river and still have any house on other river
        if AMHOR.did_i_river_straight_on_river1=='nut_straight' and AMHOR.did_i_river_quads_or_house_on_river2:
            if not extra_information.get('opp_bet_on_turn'):
                if no_players_in_pot > 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
                else:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
        if AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and AMHOR.did_i_river_quads_or_house_on_river1:
            if not extra_information.get('opp_bet_on_turn'):
                if no_players_in_pot > 2:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
                else:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False

        # bot_run120 scenario2 checked on flop and turn and board paired on river and I have a house
        # Should bet if no one bet in any position and fold to any resistance. If it was BET before
        # me I am happy to let it fold
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if (AMHOR.did_i_river_quads_or_house_on_river1 and not AMHOT.did_board_pair_on_turn1) or \
                    (AMHOR.did_i_river_quads_or_house_on_river2 and not AMHOT.did_board_pair_on_turn2):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # dr1_scenario2 straight completed on both turns, I have set on one turn and nothing on other
        # on the river I still have set on one turn same straight completed,
        # other turn I hit trips (non-top card paired)
        # It was three-ways I am in middle position from turn, and same on river
        # SPR last guy is 0.5 and first guy is huge
        # I SHOULD BET for value/semi-bluff
        if no_players_in_pot <= 3:
            if all([1 <= spr or spr >= 3 for spr in SPR_of_table_not_including_me if spr != 0]):
                # IMPORTANTLY same straights should be on river
                if AMHOT.turned_some_set_with_something_completed_turn1 and AMHOT.did_straight_complete_on_turn1 and AMHOR.two_card_combi_completing_straight_on_river1 and \
                    AMHOT.two_card_combi_completing_straight_on_turn1[0] == AMHOR.two_card_combi_completing_straight_on_river1[0]:
                    if AMHOT.did_straight_complete_on_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 in ('trips_tcp', 'trips_bcp'):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                if AMHOT.turned_some_set_with_something_completed_turn2 and AMHOT.did_straight_complete_on_turn2 and AMHOR.two_card_combi_completing_straight_on_river2 and \
                    AMHOT.two_card_combi_completing_straight_on_turn2[0] == AMHOR.two_card_combi_completing_straight_on_river2[0]:
                    if AMHOT.did_straight_complete_on_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 in ('trips_tcp', 'trips_bcp'):
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # dr3_scenario1 board paired on both flops, low card paired, checked on flop and turn and river to me - I am OOP.
        # I have second nut house with overhouse avail, everyone's SPR is >= 4, should defo BET, and CALL a BET but fold to any three bets or resistance
        if AMHOF.high_or_low_paired_board_flop1=='low' and AMHOF.high_or_low_paired_board_flop2=='low':
            if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
                if (AMHOR.rivered_second_nut_house_with_overhouse_avail_river1 or AMHOR.did_i_river_quads_or_house_on_river1=='nut_house_with_overhouse_avail') or \
                        (AMHOR.rivered_second_nut_house_with_overhouse_avail_river2 or AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail'):
                    if not guy_to_right_bet_size and my_SPR_before_any_betting >= 4 and all(spr >= 4 for spr in SPR_of_table_not_including_me.values() if spr != 0):
                        return 'BET', False

        # bot_run6_recent, both myself and opp have SPR <= 1; I have trips one board (no flush or straight completed, even though it is paired)
        # Other board I had nut straight from flop to turn and on river board paired but flush did not come in.
        # I should for sure BET or CALL a BET, given SPR  definitely BET.
        # Importantly, no flush completed on the river where I have nut straight.
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_board_pair_on_river1 and all(AMHOR.river1_suit.count(suit) <= 2 for suit in AMHOR.river1_suit) and
                AMHOR.did_i_river_quads_or_house_on_river2 and AMHOR.did_i_river_quads_or_house_on_river2 in ('trips_tcp' or 'trips_bcp') and all([self.river2_suit.count(suit) <= 2 for suit in self.river2_suit])) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOR.did_board_pair_on_river2 and all(AMHOR.river2_suit.count(suit) <= 2 for suit in AMHOR.river2_suit) and
                AMHOR.did_i_river_quads_or_house_on_river1 and AMHOR.did_i_river_quads_or_house_on_river1 in ('trips_tcp' or 'trips_bcp') and all([self.river1_suit.count(suit) <= 2 for suit in self.river1_suit])):
            if no_players_in_pot == 2:
                if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False
        # Bot_run7_recent checked until the river full-ring, on river checked to me OOP
        # I hit second nut house which wasn't there on turn, and flush completed on other river which wasn't there on the turn.
        # BET and FOLD to any raise
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if (AMHOR.rivered_second_nut_house_tcp_river1 and AMHOR.did_flush_completed_on_river2) or \
                    (AMHOR.rivered_second_nut_house_tcp_river2 and AMHOR.did_flush_completed_on_river1):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run23 recent scenario24, heads up, I had nut straight on turn and board paired on river,
        # other river I had second nut flush draw and it completed on river.
        # SPR between myself and opp is < 1. SHOULD BET AND GET IT IN FOR SURE in any circumstances
        # N.B. in real scenario it was full ring, and I should defo fold.
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_board_pair_on_river1 and AMHOR.no_flush_completed_with_board_pair_on_river1 and
                AMHOT.turned_second_nut_flush_draw_turn2 and  AMHOR.did_i_river_flush_on_river2 == 'some') or \
            (AMHOT.turned_nut_straight_turn2 and AMHOR.did_board_pair_on_river2 and AMHOR.no_flush_completed_with_board_pair_on_river2 and
                AMHOT.turned_second_nut_flush_draw_turn1 and AMHOR.did_i_river_flush_on_river1 == 'some'):
            if no_players_in_pot == 2:
                if my_SPR_before_any_betting <= 1 or highest_SPR_of_other_players_in_pot <= 1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        return 'CALL', False

        # new_bot_run1_scenario1 checked on turn and I made nut straight on the river,
        # I have nothing on the other board; someone bet but not 3-bet I should for sure call.
        # FOLD to any raise but one BET I should call.
        if extra_information.get('checked_on_turn'):
            if (AMHOR.did_i_river_straight_on_river1=='nut_straight' and not AMHOT.turned_nut_straight_turn1) or \
                    (AMHOR.did_i_river_straight_on_river2=='nut_straight' and not AMHOT.turned_nut_straight_turn2):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # new_bot_run4_scenario1 heads up I am OOP, I was aggressor on turn, I hit nut house with overhouse on river.
        # Other board (doesn't matter cos I won't code it for now), but straigh completed on turn and paired on river.
        if extra_information.get('i_bet_on_turn'):
            if not guy_to_right_bet_size and no_players_in_pot == 2:
                if AMHOR.did_i_river_quads_or_house_on_river1 == 'nut_house_with_overhouse_avail' or AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail':
                    return 'BET', False

        # Very similar to above
        # new_bot_run25; opp bet on turn, was checked on flop.
        # I turned house with overhouse avail where on flop flush completed
        # other board I have trips bcp from flop, on river I hti some house, but even with trips I would call.
        # but check no flush or straight completed* if trips only
        if extra_information.get('opp_bet_on_turn') and extra_information.get('checked_on_flop'):
            if ((AMHOR.did_i_river_quads_or_house_on_river1 == 'house_with_overhouse_avail' or AMHOR.rivered_second_nut_house_tcp_river1) and
                    (AMHOR.did_i_river_quads_or_house_on_river2 == 'some_house' or (
                            AMHOR.did_i_river_quads_or_house_on_river2=='trips_bcp' or AMHOR.did_i_river_quads_or_house_on_river2=='trips_tcp') and
                     not AMHOR.flush_completed_on_board_paired_river1 and not AMHOR.straight_completed_on_board_paired_river1)) or \
                ((AMHOR.did_i_river_quads_or_house_on_river2 == 'house_with_overhouse_avail' or AMHOR.rivered_second_nut_house_tcp_river2) and
                    (AMHOR.did_i_river_quads_or_house_on_river1 == 'some_house' or (
                            AMHOR.did_i_river_quads_or_house_on_river1=='trips_bcp' or AMHOR.did_i_river_quads_or_house_on_river1=='trips_tcp') and
                     not AMHOR.flush_completed_on_board_paired_river2 and not AMHOR.straight_completed_on_board_paired_river2)):
                if no_players_in_pot == 2:
                    if in_position:
                        if guy_to_right_bet_size:
                            return 'CALL', False
                        else:
                            return 'BET', False
                else:
                    # TODO: only if I am last to act? These are bluff catchers, as I don't have nuts
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # new_bot_run5_scenario1 I have trips tcp with ace on one turn it is double paired the turn
        # On river a higher card comes where there is another one of these cards on the other river (Q in this case)
        # And othe river nothing changed from turn.
        # And it was checked on the flop and turn.
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if (AMHOT.turned_trips_tcp_with_overcards_turn1 and len(set(AMHOT.turn1_nums)) == 2 and (14 in self.num_list) and
                    any(num in AMHOR.river2_nums and AMHOR.river1_nums.count(num) == 1 for num in AMHOR.river1_nums) and AMHOR.nothing_changed_btw_turn_and_river2):
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    # if full-ring than only bet if I have anything on the other river; even if something like flush or straight
                    # on a board paired river
                    # TODO: add more to this; like straight complete on board paired or anything weaker
                    if AMHOR.rivered_what_flush_on_board_paired_river2 and AMHOT.did_board_pair_on_turn2:
                        if not guy_to_right_bet_size:
                            return 'BET', False
            # flip rivers around
            if (AMHOT.turned_trips_tcp_with_overcards_turn2 and len(set(AMHOT.turn2_nums)) == 2 and (14 in self.num_list) and
                any(num in AMHOR.river1_nums and AMHOR.river2_nums.count(num) == 1 for num in AMHOR.river2_nums) and AMHOR.nothing_changed_btw_turn_and_river1):
                if no_players_in_pot <= 3:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                else:
                    # if full-ring than only bet if I have anything on the other river; even if something like flush or straight
                    # on a board paired river
                    if AMHOR.rivered_what_flush_on_board_paired_river1 and AMHOT.did_board_pair_on_turn1:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # new_bot_run12 scenario1 heads up on the river (I am OOP)
        # opp bet on the flop or turn, it was board paired tcp, and on the river a higher non-paired card came in and I have
        # nut house with overhouse avail.
        # Going to cover a few scenarios; look at test function comment.
        if no_players_in_pot == 2:
            if no_players_to_act_ahead_of_me == 0:  # in position
                # trips tcp on turn1 and overcard hit on river, which filled me up with house with overhouse avail
                if AMHOT.tcp_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 == 'nut_house_with_overhouse_avail' and AMHOR.river1_nums[0] > AMHOR.river1_nums[1]:
                    # if other board nuts changed on the river; (particularly flush completed or board paired)
                    if (AMHOR.did_board_pair_on_river2 and not AMHOT.did_board_pair_on_turn2) or (AMHOR.did_flush_completed_on_river2 and not AMHOT.did_flush_completed_on_turn2):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                # If it has been 3-bet dangerous, better to fold unless I have something decent on non-paired board
                                # as 99% of the time the guy will have nuts on one of the boards
                                return 'CALL', False
                    # if flush completed or board paired on the turn already
                    if (AMHOR.did_board_pair_on_river2 and AMHOT.did_board_pair_on_turn2) or (AMHOR.did_flush_completed_on_river2 and AMHOT.did_flush_completed_on_turn2):
                        if extra_information.get('checked_on_turn'):
                            if not guy_to_right_bet_size:
                                return 'BET', False
                            else:
                                if not has_it_been_three_bet:
                                    # I am likely getting rolled if it has been 3-bet
                                    return 'CALL', False

                    # no board pair or flush completed on the river on non-paired board
                    if not AMHOR.did_board_pair_on_river2 and not AMHOR.did_flush_completed_on_river2:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                return 'CALL', False

            else:  # I am OOP
                # trips tcp on turn1 and overcard hit on river, which filled me up with house with overhouse avail
                if AMHOT.tcp_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 == 'nut_house_with_overhouse_avail' and \
                        AMHOR.river1_nums[0] > AMHOR.river1_nums[1]:
                    # if other board nuts changed on the river; (particularly flush completed or board paired)
                    if (AMHOR.did_board_pair_on_river2 and not AMHOT.did_board_pair_on_turn2) or (
                            AMHOR.did_flush_completed_on_river2 and not AMHOT.did_flush_completed_on_turn2):
                        if not guy_to_right_bet_size:
                            # Worth betting since unlikely opp has nuts on both! So will be hard to raise.
                            return 'BET', False
                    # if flush completed or board paired on the turn already
                    if (AMHOR.did_board_pair_on_river2 and AMHOT.did_board_pair_on_turn2) or (
                            AMHOR.did_flush_completed_on_river2 and AMHOT.did_flush_completed_on_turn2):
                        if extra_information.get('checked_on_turn'):
                            if not guy_to_right_bet_size:
                                return 'BET', False
                            else:
                                if not has_it_been_three_bet:
                                    # TODO: consider calling if I have something decent on other board; as opp could also have hit nut house with overhouse avail
                                    # and if he has overhouse then it is just a cooler.
                                    return 'CALL', False

                    # no board pair or flush completed on the river on non-paired board
                    if not AMHOR.did_board_pair_on_river2 and not AMHOR.did_flush_completed_on_river2:
                        if guy_to_right_bet_size:
                            return 'CALL', False

            # Same as above but rivers switched
            if AMHOT.tcp_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' and AMHOR.river2_nums[0] > AMHOR.river2_nums[1]:
                # if other board nuts changed on the river; (particularly flush completed or board paired)
                if (AMHOR.did_board_pair_on_river1 and not AMHOT.did_board_pair_on_turn1) or (AMHOR.did_flush_completed_on_river1 and not AMHOT.did_flush_completed_on_turn1):
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            # If it has been 3-bet dangerous, better to fold unless I have something decent on non-paired board
                            # as 99% of the time the guy will have nuts on one of the boards
                            return 'CALL', False
                # if flush completed or board paired on the turn already
                if (AMHOR.did_board_pair_on_river1 and AMHOT.did_board_pair_on_turn1) or (AMHOR.did_flush_completed_on_river1 and AMHOT.did_flush_completed_on_turn1):
                    if extra_information.get('checked_on_turn'):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                # I am likely getting rolled if it has been 3-bet
                                return 'CALL', False

                # no board pair or flush completed on the river on non-paired board
                if not AMHOR.did_board_pair_on_river1 and not AMHOR.did_flush_completed_on_river1:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        else:  # I am OOP
            # trips tcp on turn1 and overcard hit on river, which filled me up with house with overhouse avail
            if AMHOT.tcp_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 == 'nut_house_with_overhouse_avail' and \
                    AMHOR.river1_nums[0] > AMHOR.river1_nums[1]:
                # if other board nuts changed on the river; (particularly flush completed or board paired)
                if (AMHOR.did_board_pair_on_river1 and not AMHOT.did_board_pair_on_turn1) or (
                        AMHOR.did_flush_completed_on_river1 and not AMHOT.did_flush_completed_on_turn1):
                    if not guy_to_right_bet_size:
                        # Worth betting since unlikely opp has nuts on both! So will be hard to raise.
                        return 'BET', False
                # if flush completed or board paired on the turn already
                if (AMHOR.did_board_pair_on_river1 and AMHOT.did_board_pair_on_turn1) or (
                        AMHOR.did_flush_completed_on_river1 and AMHOT.did_flush_completed_on_turn1):
                    if extra_information.get('checked_on_turn'):
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            if not has_it_been_three_bet:
                                # TODO: consider calling if I have something decent on other board; as opp could also have hit nut house with overhouse avail
                                # and if he has overhouse then it is just a cooler.
                                return 'CALL', False

                # no board pair or flush completed on the river on non-paired board
                if not AMHOR.did_board_pair_on_river1 and not AMHOR.did_flush_completed_on_river1:
                    if guy_to_right_bet_size:
                        return 'CALL', False

        # new_bot_run25_scenario1_2
        # checked on flop and turn short-handed (min ber actually)
        # one flop was paired all the way, bcp. Other board where I made second nut flush by the river
        # nothing completed until the river.
        # I am IP short-handed (doesn't matter position I think), I should BET
        if (AMHOR.rivered_second_nut_flush_river1 and AMHOF.is_board_paired_on_flop2) or \
                (AMHOR.rivered_second_nut_flush_river2 and AMHOF.is_board_paired_on_flop1):
            if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
                if no_players_in_pot <= 3 and not guy_to_right_bet_size:
                    return 'BET', False

        # BLUFF/SEMI-BLUFF
        # new_bot_run16; heads up I am IP
        # I have trips bcp on the flop, non-paired card is higher
        # I bet on flop and went check check on the turn
        # On river a flush completed on the other board that's not paired, it is a flush that is different to the flush draw on the flop
        # Opp min-bets/checks; my_spr is 2 and his is 3; should for sure BET as semi-bluff/bluff
        # For good measure, add that no flush completed on my trips bcp board
        if extra_information.get('i_bet_on_flop') and extra_information.get('checked_on_turn') and no_players_in_pot == 2 and in_position:
            if (AMHOF.flopped_trips_bcp_not_shared_flop1 and AMHOR.no_flush_completed_with_board_pair_on_river1 and (AMHOF.is_flop2_rainbow or (AMHOF.nut_flush_suit_flop2 !=AMHOR.nut_flush_suit_river2))) or \
                    (AMHOF.flopped_trips_bcp_not_shared_flop2 and AMHOR.no_flush_completed_with_board_pair_on_river2 and (AMHOF.is_flop1_rainbow or (AMHOF.nut_flush_suit_flop1 !=AMHOR.nut_flush_suit_river1))):
                if not guy_to_right_bet_size and my_SPR_before_any_betting <= 4 and higest_SPR_of_other_players_in_pot <= 4:
                    return 'BET', False

        # Bluff catcher with good equity new_bot_run7_scenario2
        # TODO: check board is not paired with same top card? or card that completes one straight
        if no_players_in_pot == 2:
            if not AMHOT.did_board_pair_on_turn1 and not AMHOT.did_board_pair_on_turn2:
                if (((AMHOR.rivered_nut_straight_on_board_paired_river1 and (AMHOR.rivered_nut_straight_on_board_paired_river2 or AMHOT.turned_nut_straight_turn2)) or
                        (AMHOR.rivered_nut_straight_on_board_paired_river2 and (AMHOR.rivered_nut_straight_on_board_paired_river1 or AMHOT.turned_nut_straight_turn1)))
                        and not AMHOR.flush_completed_on_board_paired_river1 and not AMHOR.flush_completed_on_board_paired_river2):
                    if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                        if not guy_to_right_bet_size:
                            return 'BET', False
                        else:
                            return 'CALL', False

        # BLUFF catcher with good equity heads up; checked on flop and opp bet on turn, I am IP to him, heads up.
        # old_bot_run5_scenario1; nut house with overhouse avail on turn,
        # on river other board I hit some straight (non-nut); and board paired river I have second nut house with overhouses avail
        # should call a bet (I THINK)
        if extra_information.get('checked_on_flop') and extra_information.get('opp_bet_on_turn') and no_players_in_pot == 2 and am_i_in_position_to_bettor:
            if (AMHOT.turned_nut_house_with_overhouse_avail_turn1 and
                    (AMHOR.did_i_river_straight_on_river2 in ('some_straight', 'second_nut_straight'))) or \
                (AMHOT.turned_nut_house_with_overhouse_avail_turn2 and
                    (AMHOR.did_i_river_straight_on_river1 in ('some_straight', 'second_nut_straight'))):
                if guy_to_right_bet_size:
                    return 'CALL', False

        # BLUFF CATCHER; checked on flop and turn, on river it is short-handed or heads up
        # old_bot_run6_1 scenario2; opponent bets;
        # I have second nut house with overhouse avail, where board paired on river.
        # other river I rivered trips
        # TODO: add that on the board where I have trips no straight or flush completed? - I prefer this.
        #   because in this scenario the flush completes and I don't love the call
        if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
            if (not AMHOT.did_board_pair_on_turn1 and AMHOR.rivered_second_nut_house_with_overhouse_avail_river1 and AMHOR.did_i_river_quads_or_house_on_river2 in ('trips_tcp', 'trips_bcp')) or \
                    (not AMHOT.did_board_pair_on_turn2 and AMHOR.rivered_second_nut_house_with_overhouse_avail_river2 and AMHOR.did_i_river_quads_or_house_on_river1 in ('trips_tcp', 'trips_bcp')):
                if no_players_in_pot <= 3:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # SIMILAR-ish to above; heads up checked to me; I was aggressor on turn
        # snips2_scenario1; I had second nut house with one overhouse avail on turn;
        # and either nothing completed on other turn or I have something;
        # If I have something on other river I would BET if checked to me, otherwise check and take equity
        # OR if something completed on turn and nuts changed on river
        if extra_information.get('i_bet_on_turn') and no_players_in_pot == 2 and in_position:
            if (AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn1 and
                    (AMHOR.did_i_river_straight_on_river2 or AMHOR.did_i_river_flush_on_river2 or AMHOR.did_i_river_quads_or_house_on_river2 or
                     (AMHOR.rivered_two_pair_with_top_pair_nothing_complete_river1))) or \
                (AMHOT.turned_second_nut_house_with_one_overhouse_avail_turn2 and
                    (AMHOR.did_i_river_straight_on_river1 or AMHOR.did_i_river_flush_on_river1 or AMHOR.did_i_river_quads_or_house_on_river1 or
                     (AMHOR.rivered_two_pair_with_top_pair_nothing_complete_river2))):
                if not guy_to_right_bet_size:
                    return 'BET', False

        # Continuation from new_bot_run30_turn_scenario3;
        # checked or opp bet on turn when it was checked on flop and top card paired on turn
        # and on turn I have top set noth completed, and on river straight completed with ONE combi
        # I am copying the turn code right into below
        if (AMHOT.board_pair_top_card_turn1 and not AMHOF.is_board_paired_on_flop1 and AMHOT.turn1_nums[2] <= 7 and
            AMHOT.turned_top_set_nothing_completed_turn2) or \
            (AMHOT.board_pair_top_card_turn2 and not AMHOF.is_board_paired_on_flop2 and AMHOT.turn2_nums[2] <= 7
             and AMHOT.turned_top_set_nothing_completed_turn1):
            # Weird way of checking river card non-paired is higher than highest non-paired turn card, but it works
            if (AMHOT.board_pair_top_card_turn1 and sum(AMHOR.river1_nums[:3]) > sum(AMHOT.turn1_nums[:3]) and (AMHOR.nothing_completed_river2 or len(AMHOR.two_card_combi_completing_straight_on_river2) == 1)) or \
                (AMHOT.board_pair_top_card_turn2 and sum(AMHOR.river2_nums[:3]) > sum(AMHOT.turn2_nums[:3]) and (AMHOR.nothing_completed_river1 or len(AMHOR.two_card_combi_completing_straight_on_river1) == 1)):
                if extra_information.get('opp_bet_on_turn') and not guy_to_right_bet_size:
                    if no_players_in_pot == 2 and in_position:
                        return 'BET', False
                elif guy_to_right_bet_size:
                    # IMPORTANT*****
                    # Check that the trips card is not part of the one combi of straight combination
                    if (AMHOR.two_card_combi_completing_straight_on_river1 and AMHOT.turn2_nums[0] not in AMHOR.two_card_combi_completing_straight_on_river1[0]) or \
                        (AMHOR.two_card_combi_completing_straight_on_river2 and AMHOT.turn1_nums[0] not in AMHOR.two_card_combi_completing_straight_on_river2[0]):
                        return 'CALL', False

        # SEMI-BLUFF/equity specific scenario; heads up OOP
        # opp bet on flop where no board paired and I called, on turn some board paired and checked around
        # on river I have some house on board paired, and other river I have blockers to straight completed or nothing completed or weird straight completed
        if extra_information.get('opp_bet_on_flop') and extra_information.get('checked_on_turn'):
            if not AMHOF.is_board_paired_on_flop1 and not AMHOF.is_board_paired_on_flop2:
                if (AMHOT.did_board_pair_on_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 and AMHOR.two_nut_straight_nums_accounted_for_river2) or \
                    (AMHOT.did_board_pair_on_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 and AMHOR.two_nut_straight_nums_accounted_for_river1):
                    if no_players_in_pot == 2:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # snips2_scenario5; rivered nut straight and a boat that wasn't there on the turn
        if (AMHOR.did_i_river_quads_or_house_on_river1 and not AMHOT.did_board_pair_on_turn1 and AMHOR.did_i_river_straight_on_river2=='nut_straight' and not AMHOT.turned_nut_straight_turn2) or \
            (AMHOR.did_i_river_quads_or_house_on_river2 and not AMHOT.did_board_pair_on_turn2 and AMHOR.did_i_river_straight_on_river1=='nut_straight' and not AMHOT.turned_nut_straight_turn1):
            if no_players_in_pot == 2:
                if extra_information.get('i_bet_on_turn') or extra_information.get('opp_bet_on_turn'):
                    if not guy_to_right_bet_size:
                        return 'BET', True
                    else:
                        if not has_it_been_three_bet:  # to be clear I want to RAISE if it has not been 3-bet.
                            return 'BET', False
                        else:
                            return 'CALL', False  # call if it has been 3-bet
            else:
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        # I THINK should call 3-bet, but I'm not super keen
                        if not has_it_been_three_bet:
                            return 'CALL', False
                        else:
                            if my_SPR_before_any_betting <= 4:
                                return 'BET', False

        # SEMI-B + Equity
        # snips2_scenario7; heads up I am IP and aggressor on turn
        # On turn I have top two pair on rainbow, two pairs are above 10 and one is Ace
        # other board I had a big draw, which bricked; board paired on that board, and two of the
        # board pairing cards accounts for the only nut straight that is on the river where I had top
        # two on the turn.
        # Checked to me, as long as SPR is >= 2 -> BET
        if extra_information.get('i_bet_on_turn'):
            if (AMHOT.turned_top_two_pair_above_ten_turn1 and AMHOT.turn1_nums[0] == 14 and AMHOR.two_nut_straight_nums_accounted_for_river1 and
                len(AMHOT.two_card_combi_completing_straight_on_river1) == 1 and not AMHOR.did_flush_completed_on_river1) or \
                (AMHOT.turned_top_two_pair_above_ten_turn2 and AMHOT.turn2_nums[0] == 14 and AMHOR.two_nut_straight_nums_accounted_for_river2 and
                 len(AMHOR.two_card_combi_completing_straight_on_river2) == 1 and not AMHOR.did_flush_completed_on_river2):
                if no_players_in_pot == 2 and in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False

    def flush_on_river_play(self, AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                            hand_ratings_river2_summary, guy_to_right_bet_size,
                            extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                            higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting, no_players_in_pot,
                            in_position):

        if self.did_i_river_flush_on_river1 == 'nut' or self.did_i_river_flush_on_river2 == 'nut':
            return 'BET', False

        # bot_run91_scenario2 rivered second nut flush that wasn't there on turn, and other river hit some set on straight completed board
        if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
            if (AMHOR.rivered_second_nut_flush_river1 and not AMHOT.did_flush_completed_on_turn1 and AMHOT.turned_some_set_turn2 and AMHOR.did_straight_complete_on_river2) or \
                (AMHOR.rivered_second_nut_flush_river2 and not AMHOT.did_flush_completed_on_turn2 and AMHOT.turned_some_set_turn1 and AMHOR.did_straight_complete_on_river1):
                if guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0 and not has_it_been_three_bet:
                    return 'CALL', False
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # BLUFFING heads up
        # bot_run97 scenario3 I am OOP, opp bet on flop where straight completes one board and nothing on other
        # flush completes on the straight board and straight completes on other turn. Opp checks turn.
        # Nothing changes on river, I should BET, see test function explanation if not clear why
        if extra_information.get('opp_bet_on_flop') and not extra_information.get('opp_checked_on_turn'):
            if no_players_in_pot == 2:
                if (AMHOF.is_straight_completed_on_flop1 and AMHOF.nothing_completed_flop2 and
                    AMHOT.did_flush_completed_on_turn1 and AMHOT.did_straight_complete_on_turn2 and
                     AMHOR.did_flush_completed_on_river1 and AMHOR.did_straight_complete_on_river2) or \
                    (AMHOF.is_straight_completed_on_flop2 and AMHOF.nothing_completed_flop1 and
                     AMHOT.did_flush_completed_on_turn2 and AMHOT.did_straight_complete_on_turn1 and
                     AMHOR.did_flush_completed_on_river2 and AMHOR.did_straight_complete_on_river1):
                    if not guy_to_right_bet_size and my_SPR_before_any_betting >= 2 and higest_SPR_of_other_players_in_pot >= 2:
                        return 'BET', False

        # bot_run23_recent scenario1, unusual straight completed (or any straight completed) and I have nut straight.
        # other river flush completed, checked to me and I am last to act; SHOULD BET.
        if (AMHOR.did_i_river_straight_on_river1=='nut_straight' and AMHOR.did_flush_completed_on_river2) or \
                (AMHOR.did_i_river_straight_on_river2=='nut_straight' and AMHOR.did_flush_completed_on_river1):
            if not guy_to_right_bet_size and no_players_to_act_ahead_of_me <= 1:
                return 'BET', False
            # TODO; think about if no one bet to you and you are OOP? OR if someone bets, want to call? more likely they have
            # straight than the flush, but if I don't have flush, then I odds are I am getting rolled, so realise equity and check.

        # new_bot_run22_scenario1 straights completed on turn, and myself or opp bet
        # on the river both flushes completed; OF THE SAME SUIT
        # I am IP to opp heads up and it is checked to me.
        # SPR > 1 then I SHOULD BET as BLUFF
        if no_players_in_pot == 2 and in_position:
            if ((AMHOT.did_straight_complete_on_turn1 or AMHOT.did_straight_complete_on_turn2) and
                AMHOR.did_flush_completed_on_river1 and AMHOR.did_flush_completed_on_river2 and
                self.nut_flush_suit_river1 == self.nut_flush_suit_river2):
                if extra_information.get('i_bet_on_turn') or extra_information.get('opp_bet_on_turn'):
                    if not guy_to_right_bet_size:
                        if my_SPR_before_any_betting > 1 and higest_SPR_of_other_players_in_pot > 1:
                            return 'BET', False

        # new_bot_run21_scenario2
        # heads up, SPR <= 1.5
        # On turn straights completed and either myself or opp bet.
        # On river both flushes completed and I have both flushes (in this case one above 10 other below 10)
        # I should for sure BET.
        # N.B. Check that they are DIFFERENT flushes.
        if AMHOR.did_i_river_flush_on_river1=='some' and AMHOR.did_i_river_flush_on_river2=='some' and AMHOR.nut_flush_suit_river1 != AMHOR.nut_flush_suit_river2:
            if extra_information.get('i_bet_on_turn') or extra_information.get('opp_bet_on_turn'):
                if no_players_in_pot == 2:
                    if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                        return 'BET', False
                if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me == 0:
                    if not guy_to_right_bet_size and my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                        return 'BET', False

        # new_bot_run16_scenario1;
        # checked on flop and turn and river to me where I am IP
        # one board flush completed since flop and I have flush
        # Other flush completed on turn, shoudl bet for sure on river
        if (AMHOF.is_flush_completed_on_flop1 and AMHOT.did_flush_completed_on_turn2 and not AMHOR.did_board_pair_on_river1 and not AMHOR.did_board_pair_on_river2) or \
                (AMHOF.is_flush_completed_on_flop2 and AMHOT.did_flush_completed_on_turn1 and not AMHOR.did_board_pair_on_river1 and not AMHOR.did_board_pair_on_river2):
            if not guy_to_right_bet_size and extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
                return 'BET', False

        # new_bot_run16_scenario8
        # Flush completed on river, someone bet who I am IP to, and I have nut straight on other river;
        # it was checked on turn and neither flush nor straight had completed -> raise? Can call for now
        # TODO: consider raise?
        if (AMHOR.did_i_river_flush_on_river1=='some' and AMHOR.did_i_river_straight_on_river2=='nut_straight' and not AMHOT.did_flush_completed_on_turn1 and not AMHOT.turned_nut_straight_turn2) or \
            (AMHOR.did_i_river_flush_on_river2=='some' and AMHOR.did_i_river_straight_on_river1=='nut_straight' and not AMHOT.did_flush_completed_on_turn2 and not AMHOT.turned_nut_straight_turn1):
            if guy_to_right_bet_size and not has_it_been_three_bet and extra_information.get('checked_on_turn'):
                return 'CALL', False

        # new_bot_run41_scenario1;
        # Second nut straight on the turn and flush completed on other turn, it was checked short-handed.
        # someone bet on the river, I should call for sure; in this case my SPR is just shy of 2.5
        # TODO: I can see hwo I could be dominated if someone had nut straight and nut flush on turn and checking to faint weakness
        #   need to add something to prevent this -> SPR check? But IDK
        if (AMHOR.rivered_second_nut_straight_river1 and AMHOR.did_i_river_flush_on_river2 == 'some'
            and AMHOT.turned_second_nut_straight_turn1 and AMHOT.turned_some_flush_turn2) or \
                (AMHOR.rivered_second_nut_straight_river2 and AMHOR.did_i_river_flush_on_river1 == 'some'
                 and AMHOT.turned_second_nut_straight_turn2 and AMHOT.turned_some_flush_turn1):
            if extra_information.get('checked_on_turn'):
                if no_players_in_pot <= 3:
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # check/fold - I don't have a strong enough hand
        if not guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False

    def straight_completed_play(self, AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                                hand_ratings_river2_summary, guy_to_right_bet_size,
                                extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting,
                                no_players_in_pot, in_position):
        # new_bot_run30_scenario3;
        # If I hit nut straight on the river that wasn't there on the turn, I should call ANY bet, in 99% of cases.
        if (AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and not AMHOT.turned_nut_straight_turn1) or \
            (AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and not AMHOT.turned_nut_straight_turn2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False, True

        # snips2_scenario3; I was aggressor on turn with second nut straight
        # on river nothing changed and I hit nut straight on other board;
        # I should be willing to get it in or calling a 3-bet at the very least.
        if extra_information.get('i_bet_on_turn'):
            if (AMHOT.turned_second_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and not AMHOR.rivered_second_nut_straight_river1) or \
                (AMHOT.turned_second_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and not AMHOR.rivered_second_nut_straight_river2):
                if not guy_to_right_bet_size:
                    return 'BET', True, True
                else:
                    if not has_it_been_three_bet:
                        return 'BET', False, True
                    else:
                        # if 3-bet I like to call. as I technically don't have nut nut, but opp likely doesn't either given I was aggressor on turn with second nuts that didn't change
                        return 'CALL', False, True
        # Same as above but let's say it checked on the turn and on the river I hit second nut straight and nut straight
        # TODO: before calling something big off, check that the nut straights DO NOT compose of the same cards
        if extra_information.get('checked_on_turn'):
            if (AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and AMHOR.rivered_second_nut_straight_river1) or \
                (AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and AMHOR.rivered_second_nut_straight_river2):
                if not guy_to_right_bet_size:
                    return 'BET', True, True
                else:
                    if not has_it_been_three_bet:
                        return 'BET', False, True
                    else:
                        # TODO: check here nut straights are not made up of same nums**
                        return 'CALL', False, True

        # In the actual scenario board paired, but even if it didn't I would play like this; since it is more for other board*
        # SEMI-B + Equity
        # snips2_scenario7; heads up I am IP and aggressor on turn
        # On turn I have top two pair on rainbow, two pairs are above 10 and one is Ace
        # other board I had a big draw, which bricked; board paired on that board, and two of the
        # board pairing cards accounts for the only nut straight that is on the river where I had top
        # two on the turn.
        # Checked to me, as long as SPR is >= 2 -> BET
        if extra_information.get('i_bet_on_turn'):
            if (AMHOT.turned_top_two_pair_above_ten_turn1 and AMHOT.turn1_nums[
                0] == 14 and AMHOR.two_nut_straight_nums_accounted_for_river1 and
                len(AMHOT.two_card_combi_completing_straight_on_river1) == 1 and not AMHOR.did_flush_completed_on_river1) or \
                    (AMHOT.turned_top_two_pair_above_ten_turn2 and AMHOT.turn2_nums[
                        0] == 14 and AMHOR.two_nut_straight_nums_accounted_for_river2 and
                     len(AMHOR.two_card_combi_completing_straight_on_river2) == 1 and not AMHOR.did_flush_completed_on_river2):
                if no_players_in_pot == 2 and in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False

        return 'filler', 'filler', False

    def special_case_checker(self, AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                             hand_ratings_river2_summary, guy_to_right_bet_size,
                             extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                             higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting, no_players_in_pot,
                             in_position, chips_detection, highest_spr_of_bettors_and_callers,
                             biggest_bet, pot_size):
        """
        Will hold special cases where we deviate from the usual play, which is often
        times generic that covers a wide range.
        """
        # Special case 1:
        # new_bot_run20 scenario1; was running through directly below this;
        # where K J 10 on turn and Q hit on the river making it easier to have nut straight
        # what's more is I have nothing much (top pair) on the other river.
        # Prefer a check (potentially fold) - if nothing changed on the other turn, but hopefully it
        # goes check check
        # N.B. our SPR is <= 1.5 in this case*** check that if it is more than 0.7 sized bet, then fold.
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.straight_got_easier_to_make_on_river1 and not any(
                hand_ratings_river2_summary[rated] for rated in hand_ratings_river2_summary)) or \
            (AMHOT.turned_nut_straight_turn2 and AMHOR.straight_got_easier_to_make_on_river2 and not any(
                hand_ratings_river1_summary[rated] for rated in hand_ratings_river1_summary)):
            if not guy_to_right_bet_size:
                return True, 'CALL', False
            else:
                # checking highest_spr_of_bettors_and_callers may not do it, because if a shorty bets and someone
                # with high SPR calls? I think only way to do it is to check the bet size.
                if my_SPR_before_any_betting >= 0.65 and biggest_bet >= 0.65*pot_size:
                    print('special_case hit on river, FOLDING')
                    logging.info('special_case hit on river, FOLDING')
                    return True, 'FOLD', False
                else:
                    return True, 'CALL', False

        return None, 'filler', 'filler'


    def overhouse_on_river_play(self, AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                guy_to_right_bet_size, extra_information, has_it_been_three_bet,
                                higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting,
                                no_players_to_act_ahead_of_me):
        if AMHOR.did_i_river_quads_or_house_on_river1 == 'overhouse':
            if hand_ratings_river2_summary.get('shared_nuts'):
                return 'BET', True
            if any(hand_ratings_river2_summary.get(rating) for rating in hand_ratings_river2_summary):
                return 'BET', True
            elif self.num_list.count(self.river1_nums[0]) >= 2:
                # If I have the nut overhouse ; only losing to quads
                return 'BET', True
            # new_bot_run13_scenario2 ; checked on flop and turn
            if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # new_bot_run16_scenario4 - why you DO NOT want to raise it unless you have something on other river
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                # bot_run41_scenario1
                if not guy_to_right_bet_size:
                    # i.e. opp bet on turn then checked on river, and board wasn't paired on turn
                    if extra_information.get('opp_bet_on_turn') and no_players_to_act_ahead_of_me == 0:
                        if not AMHOT.did_board_pair_on_turn1:
                            return 'BET', False
                # bot_run28_scenario2_rivered_overhouse_checked_on_turn
                # TODO consider only calling if I am last to act?, since I am only considering one river; was a BET here before
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
        if AMHOR.did_i_river_quads_or_house_on_river2 == 'overhouse':
            if hand_ratings_river1_summary.get('shared_nuts'):
                return 'BET', True
            if any(hand_ratings_river1_summary.get(rating) for rating in hand_ratings_river1_summary):
                return 'BET', True
            elif self.num_list.count(self.river2_nums[0]) >= 2:
                return 'BET', True
            # new_bot_run13_scenario2 ; checked on flop and turn
            if extra_information.get('checked_on_flop') and extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    # new_bot_run16_scenario4 - why you DO NOT want to raise it unless you have something on other river
                    if not has_it_been_three_bet:
                        return 'CALL', False
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('opp_bet_on_turn') and no_players_to_act_ahead_of_me == 0:
                        if not AMHOT.did_board_pair_on_turn2:
                            return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        if guy_to_right_bet_size:
            return 'FOLD', False
        else:
            return 'CALL', False


    def analyse_my_hand_against_river(self, my_position, guy_to_right_bet_size, extra_information,
                                      AMHOF, AMHOT, AMHOR, no_players_to_act_ahead_of_me,
                                      hand_ratings_river1, hand_ratings_river2,
                                      hand_ratings_river1_summary, hand_ratings_river2_summary,
                                      has_it_been_three_bet, no_players_in_pot,
                                      my_SPR_before_any_betting, SPR_of_table_not_including_me,
                                      am_i_in_position_to_bettor, pos_of_bettor_on_turn, chips_detection,
                                      biggest_bet, pot_size):
        """
        1) Non-shared nuts
            - nut flush
            - overhouse (removed, condifered separately)
            - quads
            - straight flush
            - non-shared house (other paired card is on other board) - and it is top card paired
            - top set nothing completed

        2) Shared nuts:
            - nut straight
            - nut house

        4) sth_strong_nothing_completed_on_river
            - any set nothing complete
            - top two pair with nothing completed
            - two pair with top pair nothing completed

        5) sth_strong_completed_on_river
            - flush made on river, and I have some flush
            - non-nut straight made on river, no straight available on turn
            - any house made on river (with flush or straight completed on turn)

        6) ratings_based_on_made_turn
        Although not rated I have some scenarios where I hit something on the turn, where the turn completed
        like a straight completed or flush completed and I don't have the nut straight or nut flush but have
        some flush or straight and it was e.g. checked around on turn, then I know chances are my made hand is good.
        """
        lowest_spr_of_bettors_and_callers, highest_spr_of_bettors_and_callers = None, None
        pos_of_bettors_and_callers = [opp for opp in chips_detection if chips_detection[opp]]
        higest_SPR_of_other_players_in_pot = max(SPR_of_table_not_including_me.values())
        lowest_SPR_of_other_players_in_pot = min([spr for spr in SPR_of_table_not_including_me.values() if spr != 0])

        if guy_to_right_bet_size:
            lowest_spr_of_bettors_and_callers = min(
                SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp!=my_position)
            highest_spr_of_bettors_and_callers = max(
                SPR_of_table_not_including_me.get(opp) for opp in pos_of_bettors_and_callers if opp!=my_position)

        in_position = True if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0) else False

        # non-shared nuts on one river
        if hand_ratings_river1_summary.get('non_shared_nuts') or hand_ratings_river2_summary.get('non_shared_nuts'):
            return 'BET', True

        # V IMP - general exploit;
        # TODO: I added heads up later - I think this is right, but consider
        # If straight is made on turn or nut house on turn and someone bets and I am IP to them.
        # If nothing changes on the river where I have (shared) nuts on the turn, and they check to me -> BET
        # Idea is that they may be playing the other board and it changed nuts; or even on turn flush completed and I called as I have nut straight
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1=='nut_straight') or (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2=='nut_straight') or \
                (AMHOT.turned_nut_house_turn1 and AMHOR.did_i_river_quads_or_house_on_river1 in ('nut_house', 'nut_house_with_overhouse_avail')) or (AMHOT.turned_nut_house_turn2 and AMHOR.did_i_river_quads_or_house_on_river2 in ('nut_house', 'nut_house_with_overhouse_avail')):
                if extra_information.get('opp_bet_on_turn') and pos_of_bettor_on_turn < my_position:
                    if no_players_in_pot == 2:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # Initially flowing through below
        # new_bot_run16_scenario6; rivered second nut flush, flush completed on the turn and it was checked around
        # other river I have nut straight,
        # It's been BET, I should raise. If three-bet and only myself and opp in pot then should call, OR call anything? I think so, can change later
        if (AMHOR.rivered_second_nut_flush_river1 and AMHOR.did_i_river_straight_on_river2=='nut_straight' and AMHOT.did_flush_completed_on_turn1) or \
                (AMHOR.rivered_second_nut_flush_river2 and AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and AMHOT.did_flush_completed_on_turn2):
            if extra_information.get('checked_on_turn'):
                if guy_to_right_bet_size:
                    if not has_it_been_three_bet:
                        return 'BET', False
                else:
                    return 'BET', False

        # new_bot_run9_1_scenario3 I have nut straight on turn and it was checked full-ring.
        # I still have nut straight on river, regardless of other board I should call a bet, and fold to any raise
        if extra_information.get('checked_on_turn'):
            if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1=='nut_straight') or \
                (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2=='nut_straight'):
                if guy_to_right_bet_size and not has_it_been_three_bet:
                    return 'CALL', False

        # TODO: to add bot_run41_scenario1 straight completed on turn, board paired on river and I hit some house

        # was bet into me on turn, and checked to me on river
        if AMHOR.did_board_pair_on_river1 or AMHOR.did_board_pair_on_river2:
            return self.board_paired_on_river_play(AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary, hand_ratings_river2_summary,
                                                    guy_to_right_bet_size, extra_information, has_it_been_three_bet,
                                                    no_players_to_act_ahead_of_me, higest_SPR_of_other_players_in_pot,
                                                    my_SPR_before_any_betting, no_players_in_pot, am_i_in_position_to_bettor, lowest_SPR_of_other_players_in_pot,
                                                    higest_SPR_of_other_players_in_pot, SPR_of_table_not_including_me, in_position, chips_detection,
                                                   lowest_spr_of_bettors_and_callers=lowest_spr_of_bettors_and_callers,
                                                    highest_spr_of_bettors_and_callers=highest_spr_of_bettors_and_callers)

        # if flush completed on river
        if AMHOR.did_flush_completed_on_river1 or AMHOR.did_flush_completed_on_river2:
            return self.flush_on_river_play(AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                                            hand_ratings_river2_summary, guy_to_right_bet_size,
                                            extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                            higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting,
                                            no_players_in_pot, in_position)

        # if straight flush completed on river
        if AMHOR.did_straight_complete_on_river1 or AMHOR.did_straight_complete_on_river2:
            action_on_river, check_raise, condition_met = self.straight_completed_play(AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                                                                                        hand_ratings_river2_summary, guy_to_right_bet_size,
                                                                                        extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                                                                        higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting,
                                                                                        no_players_in_pot, in_position)
            if condition_met:
                return action_on_river, check_raise


        # shared nuts on one board and SPR <= 1 on river
        if hand_ratings_river1_summary.get('shared_nuts') or hand_ratings_river2_summary.get('shared_nuts'):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                check_special_case, action, check_raise = self.special_case_checker(AMHOF, AMHOR, AMHOT, hand_ratings_river1_summary,
                                                                                    hand_ratings_river2_summary, guy_to_right_bet_size,
                                                                                    extra_information, has_it_been_three_bet, no_players_to_act_ahead_of_me,
                                                                                    higest_SPR_of_other_players_in_pot, my_SPR_before_any_betting, no_players_in_pot,
                                                                                    in_position, chips_detection, highest_spr_of_bettors_and_callers, biggest_bet, pot_size)
                if check_special_case:
                    return action, check_raise
                # SPR too shallow to do anything but get it in
                return 'BET', False
            if extra_information.get('checked_on_flop') or extra_information.get('i_bet_on_flop'):
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # shared nuts on both rivers
        if hand_ratings_river1_summary.get('shared_nuts') and hand_ratings_river2_summary.get('shared_nuts'):
            return 'BET', True
        
        # I have shared nuts on one river and something decent on the other
        if hand_ratings_river1_summary.get('shared_nuts') and (
                hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river') or
                hand_ratings_river2_summary.get('sth_strong_completed_on_river')):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            # I am IP
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    # TODO: only call if HU? here
                    # else:
                    #     # it has been 3-bet
                    #     if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                    #         return 'CALL', False  # there's a chance I am getting 3/4ed
            # I am OOP
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('checked_on_turn'):
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    # else:
                    #     # it has been 3-bet
                    #     if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river') and no_players_to_act_ahead_of_me == 0:
                    #         return 'CALL', False  # there's a good chance I am getting 3/4ed, but it's odd that opp would check on turn

        # Exactly the same as above but with rivers swapped around
        if hand_ratings_river2_summary.get('shared_nuts') and (
                hand_ratings_river1_summary.get('sth_strong_nothing_completed_on_river') or
                hand_ratings_river1_summary.get('sth_strong_completed_on_river')):
            if my_SPR_before_any_betting <= 1.5 or higest_SPR_of_other_players_in_pot <= 1.5:
                return 'BET', False
            # I am IP
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    # else:
                        # # it has been 3-bet
                        # if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river'):
                        #     return 'CALL', False  # there's a good chance I am getting 3/4ed
            # I am OOP
            else:
                if not guy_to_right_bet_size:
                    if extra_information.get('checked_on_turn') or extra_information.get('i_bet_on_turn'):
                        return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False
                    # else:
                    #     # it has been 3-bet
                    #     if hand_ratings_river2_summary.get('sth_strong_nothing_completed_on_river') and no_players_to_act_ahead_of_me == 0:
                    #         return 'CALL', False  # there's a good chance I am getting 3/4ed, but it's odd that opp would check on turn

        # Below are considerations where I HIT SOMETHING DECENT MADE ON TURN
        turned_something_made_turn1 = True if any([AMHOT.turned_second_nut_flush_turn1,
                                                   AMHOT.turned_second_nut_house_turn1, AMHOT.turned_weak_house_turn1,
                                                   AMHOT.turned_underhouse_turn1, AMHOT.turned_trips_turn1,
                                                   AMHOT.turned_some_straight_turn1]) else False
        turned_something_made_turn2 = True if any([AMHOT.turned_second_nut_flush_turn2,
                                                   AMHOT.turned_second_nut_house_turn2, AMHOT.turned_weak_house_turn2,
                                                   AMHOT.turned_underhouse_turn2, AMHOT.turned_trips_turn2,
                                                   AMHOT.turned_some_straight_turn2]) else False

        # bot_run40 if I have set on a straight made board on turn, and it is checked all around
        # Add this set to turned_something_made_turn above, as it is decent, and likely good
        if extra_information.get('checked_on_turn'):
            if AMHOT.turned_some_set_turn1 and AMHOT.did_straight_complete_on_turn1:
                turned_something_made_turn1 = True
            if AMHOT.turned_some_set_turn2 and AMHOT.did_straight_complete_on_turn2:
                turned_something_made_turn2 = True
        
        # I hit shared nuts on one river, and something made on turn
        if ((hand_ratings_river1_summary.get('shared_nuts') and turned_something_made_turn2) or
                (hand_ratings_river2_summary.get('shared_nuts') and turned_something_made_turn1)):
            if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (no_players_in_pot == 2 and no_players_to_act_ahead_of_me== 0):
                if not guy_to_right_bet_size:
                    return 'BET', False

            if extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:  # Consider folding but if I hit something made on turn
                        return 'CALL', False       # and it was checked, then I am likely good.


            if guy_to_right_bet_size and not has_it_been_three_bet:  # Consider checking if I am IP to bettor, I don't want to
                return 'CALL', False                                 # face a check-raise if someone behind me bet

        # From running bot - if I hit any house/trips on BOTH RIVERS, at least call if not bet myself!
        if any([hand_ratings_river1['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] or
                hand_ratings_river1['sth_strong_nothing_completed_on_river']['rivered_top_two_pair_nothing_complete_river1'] or
                hand_ratings_river1['sth_strong_completed_on_river']['trips_bcp'] or
                hand_ratings_river1['sth_strong_completed_on_river']['trips_tcp'] or
                hand_ratings_river1['sth_strong_completed_on_river']['some_house']]) and \
            any([hand_ratings_river2['sth_strong_nothing_completed_on_river']['any_set_nothing_complete'] or
                hand_ratings_river2['sth_strong_nothing_completed_on_river']['rivered_top_two_pair_nothing_complete_river2'] or
                hand_ratings_river2['sth_strong_completed_on_river']['trips_bcp'] or
                 hand_ratings_river2['sth_strong_completed_on_river']['trips_tcp'] or
                hand_ratings_river2['sth_strong_completed_on_river']['some_house']]):
            if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
                # TODO: maybe: ADD too if more than one person called, then lean towards folding if I have trips
                if in_position:
                    if not guy_to_right_bet_size:
                        return 'BET', False
                    else:
                        if not has_it_been_three_bet:
                            return 'CALL', False

        # See bot_run28 scenario3 checked on turn and I hit nut house on river with overhouse avail, IP
        if hand_ratings_river2['sth_strong_completed_on_river'].get('nut_house_with_overhouse_avail') or \
                hand_ratings_river1['sth_strong_completed_on_river'].get('nut_house_with_overhouse_avail'):
            if extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run40, if I river straight on river that wasn't there on turn,
        # TODO: should add that nothing changed on other board -> BET
        if extra_information.get('checked_on_turn'):
            if (not AMHOT.did_straight_complete_on_turn1 and hand_ratings_river1_summary.get('non_shared_nuts')) or \
                    (not AMHOT.did_straight_complete_on_turn2 and hand_ratings_river2_summary.get('non_shared_nuts')):
                if not guy_to_right_bet_size:
                    return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run40_scenario4 straight completed on river checked through, nothing changed on that straight board, and was BET
        # See bot_run test function description, but we won't call if there is an Ace on the river
        # later: bot_run83_scenario1 I bet on turn with nut straight and flush completed on other turn.
        # on river I have second nut straight, and flush still completed on other river, checked to me in position, heads up
        if (AMHOT.did_straight_complete_on_turn1 and AMHOR.did_straight_complete_on_river1 and AMHOR.did_i_river_straight_on_river1 and 14 not in AMHOR.river1_nums) or \
                (AMHOT.did_straight_complete_on_turn2 and AMHOR.did_straight_complete_on_river2 and AMHOR.did_i_river_straight_on_river2 and 14 not in AMHOR.river2_nums):
            if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
                if not guy_to_right_bet_size:
                    if no_players_to_act_ahead_of_me == 0:
                        return 'BET', False
                # I had a note to remove the below, but should not
                # See bot_run21_1_recent scenario1
                else:
                    if not has_it_been_three_bet and no_players_in_pot == 2:
                        return 'CALL', False

        # bot_run42_scenario2
        # I hit some straight on the turn IP, Opp check called, nothing changed on this board on river, but on other one something complete
        # Opp checked to me again -> BET
        if AMHOT.did_straight_complete_on_turn1 and AMHOT.turned_some_straight_turn1 and not AMHOR.did_board_pair_on_river1 and not AMHOR.did_flush_completed_on_river1 and (AMHOT.nothing_completed_turn2 or AMHOT.did_straight_complete_on_turn2) or \
                AMHOT.did_straight_complete_on_turn2 and AMHOT.turned_some_straight_turn2 and not AMHOR.did_board_pair_on_river2 and not AMHOR.did_flush_completed_on_river2 and (AMHOT.nothing_completed_turn1 or AMHOT.did_straight_complete_on_turn1):
            if no_players_in_pot <= 3:
                if no_players_to_act_ahead_of_me == 0:
                    if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
                        if not guy_to_right_bet_size and not has_it_been_three_bet:
                            return 'BET', False
                        else:
                            # I want to fold, unless I have hit something on other board? But then again should call because I am likely good on on non-nutted straight river
                            # Yes, proof bot_run82_scenario1 - I hit the weakest of straights.
                            # Instead I think I should change it such that if there have been no callers
                            # inbetween myself and bettor, then I can call. Otherwise FOLD.
                            # TODO: reconsider, but if last to act, then yes CALL is fine if not 3-bet

                            # YES TO THE ABOVE NOTE, it was writen before, and validated by
                            # bot_run21_1_recent_scenario2, I want to play it exactly as described
                            return 'CALL', False
                # given low SPR, I would call as long as my straight is still there on the turn where I turned a non-nutted straight,
                if my_SPR_before_any_betting <= 2.5 and (highest_spr_of_bettors_and_callers <= 2.5 or lowest_SPR_of_other_players_in_pot <= 2.5):
                    return 'CALL', False

        # bot_run47_scenario2 nut straight on turn became some straight on the river, I am in position or low SPR -> BET
        # if I have something decent on other board then BET even if SPR is not low
        if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1 == 'some_straight' and (AMHOR.did_i_river_straight_on_river2 == 'some_straight' or AMHOR.did_i_river_set_on_river2)) or \
                (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2 == 'some_straight' and (AMHOR.did_i_river_straight_on_river1 == 'some_straight' or AMHOR.did_i_river_set_on_river1)):
            if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
                return 'BET', False
            if not guy_to_right_bet_size:
                if no_players_to_act_ahead_of_me == 0:
                    return 'BET', False
            else:
                if not has_it_been_three_bet and no_players_to_act_ahead_of_me == 0:  # N.B. second condition covers if I am hu OOP and opp bet - think about it
                    return 'CALL', False

        # bot_run47 scenario2 both boards non-obvious straight completed;
        # I was aggressor on turn with top set one turn with nut flush draw, and not much on other; but on river I river a set on other river too.
        if extra_information.get('i_bet_on_turn') or extra_information.get('checked_on_turn'):
            if AMHOT.turned_top_set_nothing_completed_turn1 and self.not_obvious_straight_completed_on_river1:
                if any(hand_ratings_river2[rated] for rated in hand_ratings_river2) or (AMHOR.nothing_completed_river2 and AMHOR.did_i_river_set_on_river2) or \
                        (self.not_obvious_straight_completed_on_river2 and AMHOR.did_i_river_set_on_river2):
                    if higest_SPR_of_other_players_in_pot <= 1.3 or my_SPR_before_any_betting <= 1.3:
                        # Argument for betting because of the check on the turn or I bet on turn and it wasn't raised all in.
                        return 'BET', False
                    # TODO: take showdown? - both rivers straight completed and I have showdown value
                    # if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:
                    #     return 'BET', False
            # same as above but flipped river1 and 2
            if AMHOT.turned_top_set_nothing_completed_turn2 and self.not_obvious_straight_completed_on_river2:
                if any(hand_ratings_river1[rated] for rated in hand_ratings_river1) or (AMHOR.nothing_completed_river1 and AMHOR.did_i_river_set_on_river1) or \
                        (AMHOR.not_obvious_straight_completed_on_river1 and AMHOR.did_i_river_set_on_river1):
                    if higest_SPR_of_other_players_in_pot <= 1.3 or my_SPR_before_any_betting <= 1.3:
                        return 'BET', False
                    # if not guy_to_right_bet_size and no_players_to_act_ahead_of_me == 0:
                    #     return 'BET', False

        # bot_run47 scenario5 SEMI bluffing; checked on turn where flush completed and I have higher than 10 high flush
        # on other river either non-obv straight completed on river, nothing completed on river or straight completed on turn and nothing changed on river
        # Further down I deal with scenario where non-obv straight completed on the river, because I want to consider both
        # if I hit some straight vs. if I did not.
        if no_players_in_pot <= 3 and no_players_to_act_ahead_of_me <= 1:
            if extra_information.get('checked_on_turn'):
                if (AMHOT.did_flush_completed_on_turn1 and AMHOR.did_flush_completed_on_river1 and AMHOR.rivered_flush_above_ten_turn1 and
                    AMHOR.nothing_completed_river2) or \
                    (AMHOT.did_flush_completed_on_turn2 and AMHOR.did_flush_completed_on_river2 and AMHOR.rivered_flush_above_ten_turn2 and
                     AMHOR.nothing_completed_river1):
                    if not guy_to_right_bet_size:
                        return 'BET', False

        # Continuation from above scenario, where on the other river where straight completed,
        # I hit some straight, and on the other river I still have some flush above ten just like above
        if no_players_in_pot <= 3:
            if extra_information.get('checked_on_turn'):
                # river 1
                if (AMHOT.did_flush_completed_on_turn1 and AMHOR.did_flush_completed_on_river1 and AMHOR.rivered_flush_above_ten_turn1 and
                        (self.not_obvious_straight_completed_on_river2 or AMHOT.did_straight_complete_on_turn2)):
                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet:
                            if no_players_to_act_ahead_of_me <= 1:
                                if AMHOR.did_i_river_straight_on_river2=='some_straight':
                                    return 'CALL', False
                    else:
                        return 'BET', False
                # river2
                if (AMHOT.did_flush_completed_on_turn2 and AMHOR.did_flush_completed_on_river2 and AMHOR.rivered_flush_above_ten_turn2 and
                        (self.not_obvious_straight_completed_on_river1 or AMHOT.did_straight_complete_on_turn1)):
                    if guy_to_right_bet_size:
                        if not has_it_been_three_bet:
                            if no_players_to_act_ahead_of_me <= 1:
                                if AMHOR.did_i_river_straight_on_river1=='some_straight':
                                    return 'CALL', False
                    else:
                        return 'BET', False

        # bot_run_47_scenario6 I have nut straight on turn and was aggressor in position, checked to me on river and I still
        # have nut straight -> BET
        if extra_information.get('i_bet_on_turn'):
            if (AMHOT.turned_nut_straight_turn1 and AMHOR.did_i_river_straight_on_river1=='nut_straight') or \
                    (AMHOT.turned_nut_straight_turn2 and AMHOR.did_i_river_straight_on_river2 == 'nut_straight'):
                if not guy_to_right_bet_size:
                    if (no_players_to_act_ahead_of_me <= 1 and no_players_in_pot >= 3) or (
                            no_players_in_pot == 2 and no_players_to_act_ahead_of_me == 0):
                        return 'BET', False
                    # I am OOP
                    else:
                        # bot_run21_1_recent_scenario3 I hit nut straight on the turn I was aggressor, nothing completed on other turn
                        # On river I am heads up OOP, still have nut straight and other board straight completed.
                        # I should BET for sure, and fold to a real 3-bet
                        if no_players_in_pot == 2:
                            return 'BET', False
                else:
                    if not has_it_been_three_bet:
                        return 'CALL', False

        # bot_run74_scenario1 I have top two pair both turns and aggressor.
        # on river two weird straights complete, I check opp bets and I fold.
        # we are heads up from flop.
        # Generally, if I have something made on BOTH turns and weird straights complete on both.
        # check call bet on river.
        if extra_information.get('i_bet_on_turn') and no_players_in_pot == 2:
            if (AMHOT.turned_top_two_pair_turn1 or AMHOT.turned_some_set_turn1) and (AMHOT.turned_top_two_pair_turn2 or AMHOT.turned_some_set_turn2):
                if self.not_obvious_straight_completed_on_river1 or self.not_obvious_straight_completed_on_river2 and self.did_straight_complete_on_river1 and self.did_i_river_straight_on_river2:
                    # I am tempted to lead out if SPR <= 1.2ish like in the scenario, but check calling is better I reckon.
                    # Let him bluff. Otherwise take showdown
                    if guy_to_right_bet_size and not has_it_been_three_bet:
                        return 'CALL', False

        # DO NOT move the below into board_paired function it gets in the way of other stuff, leave it here
        # bot_run70_scenario2 it was checked on flop and turn. I hit nut straight one river, which wasn't there on the turn
        # other river is paired.
        # There is a BET but not 3-bet, I should call.
        # TODO: maybe: if I call bet someone behind me raises? Then it comes back to me
        if (AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and (not AMHOT.did_straight_complete_on_turn1 or AMHOT.turned_nut_straight_turn1)) or \
                (AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and not AMHOT.did_straight_complete_on_turn2 or AMHOT.turned_nut_straight_turn2):
            if guy_to_right_bet_size and not has_it_been_three_bet:
                return 'CALL', False
            elif no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                return 'BET', False

        # VERY SIMILAR to above, but heads up; other board I have two pair and straight is completed, and I bet on turn in this case
        # TODO: COME BACK LATER IF SHORT STACK RAISES? or someone has SPR of 3 raises
        if (AMHOR.did_i_river_straight_on_river1 == 'nut_straight' and not AMHOT.turned_nut_straight_turn1) or \
                (AMHOR.did_i_river_straight_on_river2 == 'nut_straight' and not AMHOT.turned_nut_straight_turn2):
            if extra_information.get('i_bet_on_turn') or extra_information.get('opp_bet_on_turn'):
                if no_players_in_pot == 2 and higest_SPR_of_other_players_in_pot <= 3 and my_SPR_before_any_betting >= 7:  # my_spr is crucial, ensures pot isn't huge*
                    if not guy_to_right_bet_size:
                        return 'BET', False
            if in_position:
                if not guy_to_right_bet_size:
                    return 'BET', False

        # bot_run32_scenario3 I was aggressor on turn heads up, straight completed on one turn and I just have second nut flush draw on that turn
        # other turn I have top two pair above 10, and second nut flush draw.
        # Nothing changed on the river, SPR <= 1 for both of us, checked to me.
        # I should 100% BET.
        # TODO: Add a attribute to say same straight that was completed on the turn was completed on the river (i.e. nothing changed).
        if extra_information.get('checked_on_turn') or extra_information.get('i_bet_on_turn'):
            if no_players_in_pot == 2:
                if my_SPR_before_any_betting <= 1 or higest_SPR_of_other_players_in_pot <= 1:
                    if (AMHOR.rivered_top_two_pair_nothing_complete_river1 and AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn1 and
                        AMHOT.did_straight_complete_on_turn2 and AMHOR.did_straight_complete_on_river2) or \
                        (AMHOR.rivered_top_two_pair_nothing_complete_river2 and AMHOT.turned_top_two_pair_with_A_or_K_as_top_pair_turn2 and
                        AMHOT.did_straight_complete_on_turn1 and AMHOR.did_straight_complete_on_river1):
                        return 'BET', False
                # If SPR is higher, than BET if I am IP and it is checked to me, otherwise check/call? TODO: I have not added this last part
                # fold to any real raise.
                else:
                    if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                        return 'BET', False


        # new_coord_bot_run1_river_scenario1
        # I was aggressor on turn and we are heads up and I am IP on river checked to me.
        # The straight on the turn still the nuts.
        # on the other turn where I had top two pair with lots of wrap/flush draws
        # a straight completed on that board (this is inconsequential).
        # I should BET, and fold to any raise.
        if extra_information.get('i_bet_on_turn') and no_players_in_pot == 2:
            if (AMHOT.did_straight_complete_on_turn1 and AMHOR.did_straight_complete_on_river1 and AMHOT.turned_top_two_pair_turn2) or \
                    (AMHOT.did_straight_complete_on_turn2 and AMHOR.did_straight_complete_on_river2 and AMHOT.turned_top_two_pair_turn1):
                if no_players_to_act_ahead_of_me == 0 and not guy_to_right_bet_size:
                    return 'BET', False

        # SEMI-BLUFF
        # new_bot_run16_scenario2; full ring checked on me on the river IP
        # On river I have second nut straight with 3 of the nut straight nums accounted for
        # other board doesn't really matter -> BET.
        if (self.rivered_second_nut_straight_river1 and AMHOR.three_nut_straight_nums_accounted_for_river1) or \
                (self.rivered_second_nut_straight_river2 and AMHOR.three_nut_straight_nums_accounted_for_river2):
            if in_position and not guy_to_right_bet_size:
                return 'BET', False

        # PURE bluff heads up
        # new_bot_run16_scenario9; heads up checked to me on river in position
        # it was bet by opp on flop or turn
        # on river both nut straight complete with the exact same nums; crucially this is NOT the case on the turn
        # Should BET as a bluff on the river
        if no_players_in_pot == 2 and in_position:
            if extra_information.get('opp_bet_on_flop') or extra_information.get('opp_bet_on_turn'):
                if AMHOR.two_card_combi_completing_straight_on_river1 and AMHOR.two_card_combi_completing_straight_on_river2:
                    if AMHOR.two_card_combi_completing_straight_on_river1[0] == AMHOR.two_card_combi_completing_straight_on_river2[0]:
                        if not guy_to_right_bet_size:
                            return 'BET', False

        # TODO: one big consideration is if nuts changed on the river and you are hu or even not and it is checked to you
        #TODO: ESPECIALLY HEADS UP
        # this is a high risk pay but worth it in a lot of situations, just writing here as a reminder
        # CAN ADD BLANKET BLUFF HERE! WORTH IT I THINK BUT LOOK AT SCENARIOS WHERE THIS HAS WORKED FOR OPP AND MYSELF

        # check/fold - I don't have a strong enough hand
        if not guy_to_right_bet_size:
            return 'CALL', False
        else:
            return 'FOLD', False
