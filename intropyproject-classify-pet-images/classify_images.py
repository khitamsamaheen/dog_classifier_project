#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:                                 
# REVISED DATE: 
# PURPOSE: Create a function classify_images that uses the classifier function 
#          to create the classifier labels and then compares the classifier 
#          labels to the pet image labels. This function inputs:
#            -The Image Folder as image_dir within classify_images and function 
#             and as in_arg.dir for function call within main. 
#            -The results dictionary as results_dic within classify_images 
#             function and results for the functin call within main.
#            -The CNN model architecture as model within classify_images function
#             and in_arg.arch for the function call within main. 
#           This function uses the extend function to add items to the list 
#           that's the 'value' of the results dictionary. You will be adding the
#           classifier label as the item at index 1 of the list and the comparison 
#           of the pet and classifier labels as the item at index 2 of the list.
#
##
# Imports classifier function for using CNN to classify images 
from classifier import classifier 
from torchvision import models
from torchvision.models import VGG16_Weights

# TODO 3: Define classify_images function below, specifically replace the None
#       below by the function definition of the classify_images function. 
#       Notice that this function doesn't return anything because the 
#       results_dic dictionary that is passed into the function is a mutable 
#       data type so no return is needed.
# 
def classify_images(images_dir, results_dic, model):
       """
    Uses the classifier function to classify the images and update
    the results dictionary to indicate if classifier label matches 
    pet image label.
    Parameters:
      images_dir - The (full) path to the folder of images that are to be
                   classified (string)
      results_dic - Dictionary with 'key' as image filename and 'value' as a List
             (index 0 = pet image label (string))
      model - CNN model architecture (string)
              ('resnet', 'alexnet', 'vgg')
    Returns:
      None - results_dic is mutable, so no return needed
    """
       for key in results_dic:
        # Full path to image
        image_path = images_dir + key

        # Get classifier label
        model_label = classifier(image_path, model.lower())
        # Convert to lower case and strip spaces
        model_label = model_label.lower().strip()

        # Add classifier label to results_dic
        results_dic[key].append(model_label)

        # Check if pet label is within classifier label
        if results_dic[key][0] in model_label:
            results_dic[key].append(1)  # Match
        else:
            results_dic[key].append(0)  # No Match
