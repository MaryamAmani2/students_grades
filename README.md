Topic : a program to calculate students average by using function and store them. 
Input : the number selected by user from the menu and numbers that are taken from user for calculation.
Process :  
my_module
We define a function called show_menu() to display menu and its options are:
1) add student name
2) add number
3) show average
4) show list
5) remove name
6) remove number
7) exit
 We give option as input from user and convert it to int().
Output of the function is option.
we make 2 list for name and number:
We define a function called add_name() and We take the names as input,so the function append the names to name_list. Output of this function is name_list().  
We define a function called add_number() and We take the numbers as input and convert it float ,so the function append the numbers to number_list. Output of this function is number_list().
We define a function called show_average() and calculate the average :average = sum(number_list) / len(number_list). Output of this function is average.
We define a function called show_list() and dislay the number and name list.
We define a function called remove_name() and take the remove_n(the name we want to delet) as input and remove that from name_list. Output of this function is name_list().
We define a function called remove_number() and take the remove_num(the number we want to delet) as input and convert it to float and remove that from number_list. Output of this function is number_list().
Main file
The program run in an infinite loop until the user enter the option 7.
If the user select the option 1: the user enter the name.
If the user select the option 2: the user enter the number.
If the user select the option 3: the average is calculated.
If the user select the option 4: display the lists for user.
If the user select the option 5: the user enter the name to remove.
If the user select the option 6: the user enter the number to remove.
If the user select the option  7: display bye and break.
else : display invalid option.  
