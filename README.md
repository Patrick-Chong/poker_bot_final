# POT_LIMIT_OMAHA6_BOT


STRATEGY PLO6 BOT WILL FOLLOW

1) PRE_FLOP: Strong hands only; 5k strat summary

Combos (from screenshots directly): 
    - 4 High running cards (one gap max) + double suited to AK 
    - Two wraps one to ace + double suited AK + one high pair (10 or above)
    - Triple suited one to ace two to J, one high pair, two wraps one to ace    
    - Double suited to KJ, Two pair K J, 4 card wrap to Ace 
    - Double suited to AK, one wrap to ace, one pair K 
    - Triple suited to A,Q,J, one wrap to ace, one lower pair (7)  
    - Double suited to AK, one high pair (Q), one wrap to A 
    - Triple suited to AJ10, two wraps one to ace,
    - Three pair K 10 9, double suited to K 10, 
    - Double suited one to ace and other to 10, 4 card wrap to ace, one pair 10

Only aces double suited 4-bet or more, everything else, play flop.
Idea is that I want to be able to get away if I miss completely on both. 

If I connect at all and pot is big, even if just on one board, just blast.
If SPR is very high and I don't really connect on either, fold.

Summarising & generalising the above combos (3 bet these hands, and call a 3 bet): 
- 4 high running cards with ace (i.e. 4 wraps) + double suited to AK  or two high pairs 
- 2 wraps one to ace + double suited to AK or triple suited to AJ + one high pair
- Double suited to AK + one wrap to ace, one high pair 
- Triple suited to AJ at least, one wrap to ace, one lower pair (at least 7)
- Triple suited to AJ at least, two wraps with one to ace
- Three pair at least 9 and one had to be Q at least, double suited at least

ONLY RAISE OR 3-BET OR CALL 3-BET. NEVER LIMP. 
!!!!!!!!!!!  FOR YOUR PLAY TO WORK YOU NEED FOR THERE TO BE A SIZEABLE POT  !!!!!!!


2) ON_FLOP (can add to existing code rather than replacing it)
Hand rankings:
TOP
- wrap to the AKQJ10 rainbow with top two pair; 6.75
- Top set 10 or above, with either wrap or flush draw but not both on board, and nothing completed; 6.5 or 7 
- Nut flush draw with two pair or set 6.5, with top set 7 
- Other made ones already coded!

If nothing completed on BOTH boards (!!!!!THIS IS MISSING IN THE CODE!!!!); 
What is missing is the scenario that nothing completed on either boards, and i have monsterish on one board - this is worth betting. 
This is different to having a monster on one, but the other board is completed! 

- AKQJ10 wrap on rainbow + top two pair on other board OR nut flush on either board OR set on either board
OR other board is complete dry no flush draw and no straight draws-> 7 
- Top set on board + Wrap on other OR AK flush -> 7
- Any set on board +  AK flush on other with two pair
- Or any nut wrap + something strong on other board like two pair or set
- Top set nut flush on one board -> 7

(I want to have ONE COMPLETED hand and one heavy DRAW - or two monster draws)

Important things to consider on turn for 5k strat: 
- First bettor
  (R!!!!!) - AFTER SOME THINKING, AN EPIPHANY,  the only deviation I should make for First bettor is that if I have something 
strong on one board, but lets say nothing much on other if I am first bettor and no one has shown strengthm it is worth betting to 
test the watters! - that is, if I am nutted on one hand like top two pair nut flush draw on one board, or just top set on one board! 
- Split it up as me being last to act vs. not last to act
  (so treat one person or 5 people ahead of me as the same, and same with heads up) 
- OOP with nut flush draw, check and play passively. Because you balance the times when you have the absolute coconuts and 
go for a check raise! - so you keep opp guessing. If you check in both instances, it is a good play. 
PLus it goes with the play where you only want to put money in when you have something made/strong.

Two pair with other stuff is generally quite strong unless lots of action before you! Or someone check raises!



3) ON_TURN - here you want the nuts ONLY, and call monster draws only if SPR is >= 3, otherwise fold 
Here is what I want to get it in on the turn or BET on the turn: 

HANDS TO BET or go for the check raise.
- 1) Made nut straight 2) top set noting completed on this board, and something big on other board 
if other board is not completed.
If other board is completed (flush or paired) and I have nothing on other board, then play my made straight passively. 
Unless I am last to act and checked to me, then BET!
'Something big' on other board can be any wrap, set, two pair, flush draw, 
3) If I have made Nut flush on turn on one board, bet regardless of other board.
4) top set nut flush on one board, and something strong on other call a bet or bet if checked to you.

(EVERYTHING ELSE CHECK- OR FOLD, YOU WANT TO PLAY ONLY THE NUTS ON THE TURN)
(Can add more as I record videos of the above play)


4) ON_RIVER
- Bet if I have the nuts on a non-shared board, i.e. paired board or flush completed board or top set on non-completed board
- Bet if I have nuts on one board and something strong on other and I was aggressor on turn

IF NUTS DID NOT CHANGE, I WAS AGGRESSOR ON TURN: 
- bet if checked to if I am in position
- bet if I have nuts on one at least one board

IF NUTS CHANGED ON A COMPLETED BOARD FROM TURN TO RIVER / CHANGED ON BOTH BOARDS:
- If opp checks then bet if I am in position 
- If opp bet on turn, bet now on river if I am OOP (this is heads up)



SPR SIZINGS: 
- On any street, if SPR is 4 and I bet pot, I can get it in on next street 
- If SPR if 12, I will need to check raise to get it in on the next street.



Rethinking exploit: 
PUT LESS EFFORT INTO EXPLOIT; BECAUSE YOU DON'T WANT TO RELY ON THIS MUCH, WHEN I WAS PRINTING BACK MY 
£5K I DID NOT EXPLOIT SO MUCH, MORE PLAYING MY EQUITY! - AND GETTING TO SHOWDOWN WITH THE BEST HAND. 
- In multi-way, only semi-bluff, i.e. if one board locked and another you have quite a lot of equity 
then bet if no one has bet. 
- In multi-way if both boards are locked up, then can bluff if weakness shown, still only better to do it 
in absolute position. 
- If heads up, then can just bluff in position even if I have no equity on either boards.
ONLY USE MIDDLING RATINGS FOR EXPLOIT, NOT ACTUAL PLAY
