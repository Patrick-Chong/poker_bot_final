# POT_LIMIT_OMAHA6_BOT

This poker robot is built to run against the Pokerbros application. 

It is a fully automated Poker Robot that plays Pot Limit Omaha 6-cards, double board. 

The code is split into three parts largely;
- The **first** part relates to detection of numbers, colours and positions on screen that allows the robot to understand things like when it is my turn to act, what cards I have, what the pot size is, how much others have bet, clicking buttons to BET, FOLD, CALL, etc. This is all accomplished by scanning the screen and taking screenshots.
- The **second** and third parts largely deals with the strategy side of the pokerbot. The second part in particular categorizes my hand, and determines the strength of the hand in isolation of other factors. and simply considers the community cards available to everyone
- The **third** and final part is the analysis portion of the poker robot, and it determines if my hand is strong enough to BET, CHECK or FOLD, depending also on the actions of its opponents (if they have all checked, bet, 3-bet, etc), the robot's position relative to others still in the hand, pot odds, etc. 
