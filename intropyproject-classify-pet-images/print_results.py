#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/print_results.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:
# REVISED DATE: 
# PURPOSE: Create a function print_results that prints the results statistics
#          from the results statistics dictionary (results_stats_dic). It 
#          should also allow the user to be able to print out cases of misclassified
#          dogs and cases of misclassified breeds of dog using the Results 
#          dictionary (results_dic).  
#         This function inputs:
#            -The results dictionary as results_dic within print_results 
#             function and results for the function call within main.
#            -The results statistics dictionary as results_stats_dic within 
#             print_results function and results_stats for the function call within main.
#            -The CNN model architecture as model wihtin print_results function
#             and in_arg.arch for the function call within main. 
#            -Prints Incorrectly Classified Dogs as print_incorrect_dogs within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#            -Prints Incorrectly Classified Breeds as print_incorrect_breed within
#             print_results function and set as either boolean value True or 
#             False in the function call within main (defaults to False)
#         This function does not output anything other than printing a summary
#         of the final results.
##
# TODO 6: Define print_results function below, specifically replace the None
#       below by the function definition of the print_results function. 
#       Notice that this function doesn't to return anything because it  
#       prints a summary of the results using results_dic and results_stats_dic
# 
def print_results(results_dic, results_stats_dic, model, 
                  print_incorrect_dogs = False, print_incorrect_breed = False):
         """
    Prints summary results on the classification and optionally prints incorrectly 
    classified dogs and incorrectly classified dog breeds.
    """
   
         print(f"\n\n** Results Summary for CNN Model Architecture: {model.upper()} **")
         print(f"Number of Images: {results_stats_dic['n_images']}")
         print(f"Number of Dog Images: {results_stats_dic['n_dogs_img']}")
         print(f"Number of NON-Dog Images: {results_stats_dic['n_notdogs_img']}\n")

         print(f"% Correctly Classified Dogs: {results_stats_dic['pct_correct_dogs']:.2f}%")
         print(f"% Correctly Classified Breeds: {results_stats_dic['pct_correct_breed']:.2f}%")
         print(f"% Correctly Classified NON-Dogs: {results_stats_dic['pct_correct_notdogs']:.2f}%")
         print(f"% Label Matches: {results_stats_dic['pct_match']:.2f}%\n")

    
         if print_incorrect_dogs:
            print("Incorrect Dog Classifications:")
            for key, values in results_dic.items():
                is_dog_real = values[3]
                is_dog_classifier = values[4]
                if is_dog_real != is_dog_classifier:
                   print(f"Real: {values[0]} | Classifier: {values[1]}")
         print() 

    
         if print_incorrect_breed:
            print("Incorrect Breed Classifications:")
            for key, values in results_dic.items():
                match = values[2]
                is_dog_real = values[3]
                is_dog_classifier = values[4]
                if is_dog_real == 1 and is_dog_classifier == 1 and match == 0:
                   print(f"Real Breed: {values[0]} | Classified as: {values[1]}")
         print()  

    
         return 