#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_input_args.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:                                   
# REVISED DATE: 
# PURPOSE: Create a function that retrieves the following 3 command line inputs 
#          from the user using the Argparse Python module. If the user fails to 
#          provide some or all of the 3 inputs, then the default values are
#          used for the missing inputs. Command Line Arguments:
#     1. Image Folder as --dir with default value 'pet_images'
#     2. CNN Model Architecture as --arch with default value 'vgg'
#     3. Text File with Dog Names as --dogfile with default value 'dognames.txt'
#
##
# Imports python modules
import argparse

# TODO 1: Define get_input_args function below please be certain to replace None
#       in the return statement with parser.parse_args() parsed argument 
#       collection that you created with this function
# 
def get_input_args():
     """
    Retrieves and parses the command line arguments provided by the user.
    Returns an ArgumentParser object containing these arguments.
    Command Line Arguments:
      1. --dir : Path to the pet images folder
      2. --arch : CNN model architecture (resnet, alexnet, or vgg)
      3. --dogfile : Text file containing dog names
    """
     parser = argparse.ArgumentParser()

    # 1 - path to the pet image folder
     parser.add_argument('--dir', type=str, default='pet_images/',
                        help='Path to the folder of pet images')

    # 2 - CNN model architecture
     parser.add_argument('--arch', type=str, default='vgg',
                        help='CNN model architecture to use (resnet, alexnet, vgg)')

    # 3 - dogfile with dog names
     parser.add_argument('--dogfile', type=str, default='dognames.txt',
                        help='Text file with dog names')

     return parser.parse_args()
    
