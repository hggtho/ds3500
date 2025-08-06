#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Mar  5 13:50:40 2021

@author: rachlin
"""

import copy
import matplotlib.pyplot as plt



class DRV:
    
    def __init__(self, dist=None, **kwargs):
        """ Constructor
         dist: Dictionary of value:probability pairs
         kwargs: misc parameters for other types of distributions """

        if dist is None:
            self.dist = dict() # Empty distribution
        else:
            self.dist = copy.deepcopy(dist)

        dtype = kwargs.get('type', 'discrete')

        if dtype == 'uniform':
            minval = kwargs.get('min', 0.0)
            maxval = kwargs.get('max', 1.0)
            bins = kwargs.get('bins', 10)
            pass

        elif dtype == 'normal':
            self.dist = {}
            mean = kwargs.get('mean', 0.0)
            stdev = kwargs.get('stdev', 1.0)
            bins = kwargs.get('bins', 10)
            pass

    def __getitem__(self, x):
        """ Fetching the probability associated with value x """
        return self.dist.get(x, 0.0)

    def __setitem__(self, x, p):
        self.dist[x] = p



    def E(self):
        """ Expected value E[X] """
        ev = 0.0
        for x, p in self.dist.items():
            ev = ev + x * p
        return ev



    def __add__(self, other):
        """ Add two discrete random variables Z = X (self) + Y """
        Z = DRV()
        for x, px in self.dist.items():  # value:probability pairs of this object
            for y, py in other.dist.items():
                Z[x + y] = Z[x + y] + px * py # The operator is ADD ('+')
        return Z


    def __radd__(self, a):
        """ Add a scalar, a, by the DRV """
        pass

    def __sub__(self, other):
        """ Subtract two discrete random variables  """
        pass

    def __rsub__(self, a):
        """ Subtract scalar - drv """
        pass

    def __mul__(self, other):
        """ Multiply two discrete random variables  """
        pass

    def __rmul__(self, a):
        """ Multiply a scalar, a, by the DRV """
        pass

    def __repr__(self):
        """ Human-readable string representation of the DRV
        Display each value:probability pair on a separate line.
        Round all probabilities to 5 decimal places. """
        pass

    def plot(self, title=None, xscale=None, yscale=None, show_cumulative=False,
             savefig=None, figsize=(4, 4)):
        """ Display the DRV distribution
        title: The title of the figure
        xscale: If 'log' then log-scale the x axis
        yscale: If 'log' then log-scale the y axis
        show_cummulative: If True, overlay the cummulative distribution line
        savefig: Name of .png file to save plot
        figsize: Default figure size"""

        plt.bar(self.dist.keys(), self.dist.values())
        plt.show()



    
            
            
        
