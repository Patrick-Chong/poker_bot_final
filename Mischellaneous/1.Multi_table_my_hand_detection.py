


def num_list_detection(count):
    """
    This function is used to capture num_list on all 4 tables on the pokerbros app.
    """
    common_num_cards = {'A', 'K', 'Q', 'J', '9', '8', '7', '6', '5', '4', '3', '2'}
    # table 1
    table1 = []
    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/hand_recognition/my_hand_table_1_{count}.png", region=(536, 123, 158, 39))
    # ss_of_my_hand.show()
    current_num = pytesseract.image_to_string(ss_of_my_hand, config='--psm 6')
    print(f'table1 conversion looks like: {current_num}')
    logger.info(f'Hello World')
    breakpoint()
    current_num = current_num[:len(current_num)-1]
    for num in current_num:
        if num in common_num_cards:
            table1.append(num)
    number_of_10_to_add = 6 - len(table1)
    if number_of_10_to_add > 0:
        for _ in range(number_of_10_to_add):
            table1.append('10')
    count += 1
    # table 2
    table2 = []
    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/hand_recognition/my_hand_table_2_{count}.png", region=(757, 123, 158, 39))
    # ss_of_my_hand.show()
    current_num = pytesseract.image_to_string(ss_of_my_hand, config='--psm 6')
    print(f'table2 conversion looks like {current_num}')
    # logger.info(f'my_hand_table_2 conversion for count {count} looks like: {current_num}')
    current_num = current_num[:len(current_num)-1]
    for num in current_num:
        if num in common_num_cards:
            table2.append(num)
    number_of_10_to_add = 6 - len(table2)
    if number_of_10_to_add > 0:
        for _ in range(number_of_10_to_add):
            table2.append('10')
    count += 1
    # table 3
    table3 = []
    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/hand_recognition/my_hand_table_3_{count}.png", region=(980, 123, 158, 39))
    # ss_of_my_hand.show()
    current_num = pytesseract.image_to_string(ss_of_my_hand, config='--psm 6')
    print(f'table3 conversion looks like {current_num}')
    # logger.info(f'my_hand_table_3 conversion for count {count} looks like: {current_num}')
    current_num = current_num[:len(current_num)-1]
    for num in current_num:
        if num in common_num_cards:
            table3.append(num)
    number_of_10_to_add = 6 - len(table3)
    if number_of_10_to_add > 0:
        for _ in range(number_of_10_to_add):
            table3.append('10')
    count += 1
    # table 4
    table4 = []
    ss_of_my_hand = pyautogui.screenshot(f"{sys.path[0]}/hand_recognition/my_hand_table_4_{count}.png", region=(1202, 123, 158, 39))
    # ss_of_my_hand.show()
    current_num = pytesseract.image_to_string(ss_of_my_hand, config='--psm 6')
    print(f'table4 conversion looks like {current_num}')
    # logger.info(f'my_hand_table_4 conversion for count {count} looks like: {current_num}')
    current_num = current_num[:len(current_num)-1]
    for num in current_num:
        if num in common_num_cards:
            table4.append(num)
    number_of_10_to_add = 6 - len(table4)
    if number_of_10_to_add > 0:
        for _ in range(number_of_10_to_add):
            table4.append('10')

    return table1, table2, table3, table4


# print(num_list_detection(128))



def detect_my_hand():
	"""
	The way this function is used is that you replace the path just below this, and point it to
	num_list. it will then detect num_list as per how my bot would detect it.
	"""
	path_to_my_hand = '/Users/patrickchong/Desktop/PLO6_BOT_LATEST_/' \
					  'all_the_steps_with_coordinates/step_2_my_hand/hand_recognition/my_hand_table_4_7.png'
	current_num = pytesseract.image_to_string(path_to_my_hand, config='--psm 6')
	print(f'direct after process looks like: {current_num}')

	common_num_cards = {'A', 'K', 'Q', 'J', '9', '8', '7', '6', '5', '4', '3', '2'}
	num_list = []
	current_num = current_num[:len(current_num)-1]
	for num in current_num:
		if num in common_num_cards:
			num_list.append(num)
	number_of_10_to_add = 6 - len(num_list)
	if number_of_10_to_add > 0:
		for _ in range(number_of_10_to_add):
			num_list.append('10')
	print(f'after 10 adjustment looks like: {num_list}')
	return current_num

# detect_my_hand()



def split_my_hand_into_6_cards_and_detect():
	path_to_num_list = '/Users/patrickchong/Desktop/PLO6_BOT_LATEST_/' \
					  'all_the_steps_with_coordinates/step_2_my_hand/hand_recognition/my_hand_table_4_131.png'
	num_list_image_open = Image.open(path_to_num_list)
	num_list_6_cards = [(1, 0, 26, 47), (28, 0, 52, 45), (53, 1, 77, 54),
						(80, 0, 104, 47), (107, 0, 131, 45), (133, 1, 158, 54)]
	count = 1
	num_list_detection = []
	for coordinate_split in num_list_6_cards:
		cropped_im = num_list_image_open.crop(coordinate_split)
		cropped_im.save(f"{sys.path[0]}/hand_split/individual_card_{count}.png")
		cropped_im_path = f"{sys.path[0]}/hand_split/individual_card_{count}.png"
		new_im = Image.open(cropped_im_path)
		# new_im.show()
		# breakpoint()
		current_num = pytesseract.image_to_string(cropped_im, config='--psm 6')
		num_list_detection.append(current_num)
	print(num_list_detection)
	num_list = []
	for card in num_list_detection:
		if len(card) == 2:
			num_list.append(card[0])
		elif len(card) == 3:
			num_list.append(card[:2])
	print((num_list))


# split_my_hand_into_6_cards_and_detect()
