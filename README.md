# POT_LIMIT_OMAHA_6_CARDS_ROBOT

This poker robot is built to run against the Pokerbros application. 

It is a fully automated Poker Robot that plays Pot Limit Omaha 6-cards, double board. 

The code is split into three parts largely;
- The **first** part relates to detection of numbers, colours and positions on screen that allows the robot to understand things like when it is my turn to act, what cards I have, what the pot size is, how much others have bet, clicking buttons to BET, FOLD, CALL, etc. This is all accomplished by scanning the screen and taking screenshots.
- The **second** and third parts largely deals with the strategy side of the pokerbot. The second part in particular categorizes my hand, and determines the strength of the hand in isolation of other factors. and simply considers the community cards available to everyone
- The **third** and final part is the analysis portion of the poker robot, and it determines if my hand is strong enough to BET, CHECK or FOLD, depending also on the actions of its opponents (if they have all checked, bet, 3-bet, etc), the robot's position relative to others still in the hand, pot odds, etc. 

To improve the performance of my robot, strategically, I have recorded the robots play (via screen recording), and have created unit tests that runs through the strategic part of the code to see what actions it takes and what the optimal/better action would be. As there are a very large numebr of scenarios to cover, even as I generalise a lot of the cases. 

Over time, rather than writing out each scenario in the unit test, I log the scenarios as the robot is running, and then I can simply copy and past the logs into the unit tests, which saved me a great amount of time. 
What would initially take 5-10 minutes or more to fill in each scenario manually, now took a few seconds. So much more of my time and attention can be spent on improving the strategic side of the poker bot, thus making it more profitable over time.
