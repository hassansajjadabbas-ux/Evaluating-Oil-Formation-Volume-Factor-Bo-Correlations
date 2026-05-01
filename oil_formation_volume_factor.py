import numpy as np
class Bo:

    @staticmethod
    def Bo_standing(dataframe = None,Temperature_R = None,Gas_Oil_ratio = None,sp_gr_oil = None,sp_gr_gas = None):
        T = dataframe[Temperature_R]
        gammaGas = dataframe[sp_gr_gas]
        gammaOil = dataframe[sp_gr_oil]
        Rs = dataframe[Gas_Oil_ratio]

        X = Rs * (gammaGas / gammaOil)**0.5
        Y = 1.25 * (T - 460)

        Bo = 0.9759 + 0.00012 * (X + Y)**1.2
        return Bo
    
    def Bo_Glaso(dataframe = None,Temperature_R = None,Gas_Oil_ratio = None,sp_gr_oil = None,sp_gr_gas = None):
        T = dataframe[Temperature_R]
        gammaGas = dataframe[sp_gr_gas]
        gammaOil = dataframe[sp_gr_oil]
        Rs = dataframe[Gas_Oil_ratio]

        B = (Rs * (gammaGas / gammaOil)**0.526) + (0.968 * (T - 460))
        A = -6.58511 + (2.91329 * np.log(B)) - (0.27683 * (np.log(B))**2)

        Bo = 1 + (10**A)
        return Bo
    
    @staticmethod
    def AAE_Correlation(dataframe = None,Measured_Bo = None,Correlation_Bo = None):
        """
        absolute average error (AAE).
        """
        actual_Bo = dataframe[Measured_Bo]

        if isinstance(Correlation_Bo,str) :

            Predicted_Bo = dataframe[Correlation_Bo]
        else:
            predicted_Rs = Correlation_Bo
        aae = np.abs(((Predicted_Bo - actual_Bo)/actual_Bo) * 100)
        AAE = np.mean(aae)
        
        return AAE
