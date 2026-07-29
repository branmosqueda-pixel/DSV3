import numpy as np
from ds_senior.modeling import CostMatrix, expected_binary_cost

def test_expected_cost():
    y=np.array([0,0,1,1])
    p=np.array([.1,.8,.3,.9])
    cost=expected_binary_cost(y,p,.5,CostMatrix(false_positive=2,false_negative=5))
    assert cost == 7.0
