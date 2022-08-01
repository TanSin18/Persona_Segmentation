# -*- coding: utf-8 -*-
"""
Created on Fri Jul 17 18:57:33 2020

@author: sk0759
"""

# -*- coding: utf-8 -*-
"""
Created on Wed Jun 24 15:08:28 2020

@author: sk0759
"""

def main(TEST):
    # =============================================================================
    # Packages Required
    # =============================================================================
    import pandas as pd
    from sklearn.preprocessing import LabelEncoder
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import ExtraTreesClassifier
    from sklearn.ensemble import RandomForestClassifier
    from imblearn.over_sampling import SMOTE
    
    # =============================================================================
    # Training Data
    # =============================================================================
    Training_Data_1 = pd.read_csv("C:\\Users\\sk0759\\Desktop\\BCG Segmentation\\Active_Customers.txt",sep='|',encoding='latin')
    Training_Data_2 = pd.read_csv("C:\\Users\\sk0759\\Desktop\\BCG Segmentation\\prospect_data.txt",sep='|',encoding='latin')
    
    
    # =============================================================================
    # Testing Data
    # =============================================================================
    Testing_Data = pd.read_csv("C:\\Users\\sk0759\\Desktop\\BCG Segmentation\\bcg_prospects_9\\" +str(TEST)+".txt",sep='|',encoding='latin')
    
    
    # =============================================================================
    # Subsetting Training Data
    # =============================================================================
    Training_Data_1 = Training_Data_1[['A_A8600N_ADT_AGE_45_54_YES',
'A_A8600N_ADT_AGE_FMLE_45_54_YES',
'PH_CREDEEM365D',
'PH_CREDEEM548D',
'PH_CREDEEM182D',
'A_A8600N_ADT_AGE_25_34_YES',
'A_A8600N_ADT_AGE_MALE_45_54_YES',
'PH_CREDEEM730D',
'PH_MREDEEM365D_PERC',
'A_A8600N_ADT_AGE_MALE_25_34_YES',
'PH_REDEEM365D',
'PH_REDEEM182D',
'PH_MREDEEM365D',
'PH_MREDEEM182D',
'BABY_ECOM_R',
'PH_MREDEEM730D_PERC',
'BABY_ECOM_R_DECILE',
'NUM_DEPARTMENTS',
'COUPON_TXN_DOLL_OFF_AMT',
'PH_REDEEM548D',
'BABY_R_DECILE',
'PH_MREDEEM548D',
'BABY_R',
'PH_MREDEEM548D_PERC',
'PH_MREDEEM730D',
'COUPON_TXN_DOLL_OFF_TXNS',
'PH_REDEEM730D',
'COUPON_ITEM_PCT_OFF_ITEMS',
'PH_MREDEEM182D_PERC',
'BABY_INSTORE_F_2Y',
'NUM_CLASSES',
'BABY_OFFCOUPON_R_DECILE_2Y',
'NUM_ITEM_CATEGORIES',
'BABY_OFFCOUPON_R_2Y',
'COUPON_TXN_DOLL_OFF_ITEMS',
'PH_MCPSALE730D',
'MKD_DISC_TXNS',
'PH_MCPSALE365D',
'COUPON_ITEM_PCT_OFF_TXNS',
'PH_MCPSALE548D',
'BABY_ECOM_RFM_DECILE',
'BABY_ONCOUPON_F',
'PCT_TXNS_ON_TXN_PCT_COUPON',
'BABY_ONCOUPON_R_DECILE',
'A_A8479N_NET_WORTH_10K_25K',
'BABY_ONCOUPON_R',
'CTS_ONCOUPON_M_2Y',
'BBB_RFM_DECILE',
'BBB_INSTORE_F_DECILE_2Y',
'BBB_F_DECILE',
'BBB_R',
'PH_PREDEEM182D',
'BABY_ECOM_F_DECILE',
'CUSTOMER_ID',
'SEGMENTS',
'AGE_DISTRO'
    ]]

    Training_Data_2 = Training_Data_2[['A_A8600N_ADT_AGE_45_54_YES',
'A_A8600N_ADT_AGE_FMLE_45_54_YES',
'PH_CREDEEM365D',
'PH_CREDEEM548D',
'PH_CREDEEM182D',
'A_A8600N_ADT_AGE_25_34_YES',
'A_A8600N_ADT_AGE_MALE_45_54_YES',
'PH_CREDEEM730D',
'PH_MREDEEM365D_PERC',
'A_A8600N_ADT_AGE_MALE_25_34_YES',
'PH_REDEEM365D',
'PH_REDEEM182D',
'PH_MREDEEM365D',
'PH_MREDEEM182D',
'BABY_ECOM_R',
'PH_MREDEEM730D_PERC',
'BABY_ECOM_R_DECILE',
'NUM_DEPARTMENTS',
'COUPON_TXN_DOLL_OFF_AMT',
'PH_REDEEM548D',
'BABY_R_DECILE',
'PH_MREDEEM548D',
'BABY_R',
'PH_MREDEEM548D_PERC',
'PH_MREDEEM730D',
'COUPON_TXN_DOLL_OFF_TXNS',
'PH_REDEEM730D',
'COUPON_ITEM_PCT_OFF_ITEMS',
'PH_MREDEEM182D_PERC',
'BABY_INSTORE_F_2Y',
'NUM_CLASSES',
'BABY_OFFCOUPON_R_DECILE_2Y',
'NUM_ITEM_CATEGORIES',
'BABY_OFFCOUPON_R_2Y',
'COUPON_TXN_DOLL_OFF_ITEMS',
'PH_MCPSALE730D',
'MKD_DISC_TXNS',
'PH_MCPSALE365D',
'COUPON_ITEM_PCT_OFF_TXNS',
'PH_MCPSALE548D',
'BABY_ECOM_RFM_DECILE',
'BABY_ONCOUPON_F',
'PCT_TXNS_ON_TXN_PCT_COUPON',
'BABY_ONCOUPON_R_DECILE',
'A_A8479N_NET_WORTH_10K_25K',
'BABY_ONCOUPON_R',
'CTS_ONCOUPON_M_2Y',
'BBB_RFM_DECILE',
'BBB_INSTORE_F_DECILE_2Y',
'BBB_F_DECILE',
'BBB_R',
'PH_PREDEEM182D',
'BABY_ECOM_F_DECILE',
'CUSTOMER_ID',
'SEGMENTS',
'AGE_DISTRO'
    ]]



    Training_Data = pd.concat([Training_Data_1,Training_Data_2])    
    # =============================================================================
    # Subsetting Testing Data
    # =============================================================================
    Testing_Data = Testing_Data[['A_A8600N_ADT_AGE_45_54_YES',
'A_A8600N_ADT_AGE_FMLE_45_54_YES',
'PH_CREDEEM365D',
'PH_CREDEEM548D',
'PH_CREDEEM182D',
'A_A8600N_ADT_AGE_25_34_YES',
'A_A8600N_ADT_AGE_MALE_45_54_YES',
'PH_CREDEEM730D',
'PH_MREDEEM365D_PERC',
'A_A8600N_ADT_AGE_MALE_25_34_YES',
'PH_REDEEM365D',
'PH_REDEEM182D',
'PH_MREDEEM365D',
'PH_MREDEEM182D',
'BABY_ECOM_R',
'PH_MREDEEM730D_PERC',
'BABY_ECOM_R_DECILE',
'NUM_DEPARTMENTS',
'COUPON_TXN_DOLL_OFF_AMT',
'PH_REDEEM548D',
'BABY_R_DECILE',
'PH_MREDEEM548D',
'BABY_R',
'PH_MREDEEM548D_PERC',
'PH_MREDEEM730D',
'COUPON_TXN_DOLL_OFF_TXNS',
'PH_REDEEM730D',
'COUPON_ITEM_PCT_OFF_ITEMS',
'PH_MREDEEM182D_PERC',
'BABY_INSTORE_F_2Y',
'NUM_CLASSES',
'BABY_OFFCOUPON_R_DECILE_2Y',
'NUM_ITEM_CATEGORIES',
'BABY_OFFCOUPON_R_2Y',
'COUPON_TXN_DOLL_OFF_ITEMS',
'PH_MCPSALE730D',
'MKD_DISC_TXNS',
'PH_MCPSALE365D',
'COUPON_ITEM_PCT_OFF_TXNS',
'PH_MCPSALE548D',
'BABY_ECOM_RFM_DECILE',
'BABY_ONCOUPON_F',
'PCT_TXNS_ON_TXN_PCT_COUPON',
'BABY_ONCOUPON_R_DECILE',
'A_A8479N_NET_WORTH_10K_25K',
'BABY_ONCOUPON_R',
'CTS_ONCOUPON_M_2Y',
'BBB_RFM_DECILE',
'BBB_INSTORE_F_DECILE_2Y',
'BBB_F_DECILE',
'BBB_R',
'PH_PREDEEM182D',
'BABY_ECOM_F_DECILE',
'CUSTOMER_ID',
'AGE_DISTRO'
    ]]
    

    # =============================================================================
    # Training Data Mainpulaiton
    # =============================================================================
    Training_Data = Training_Data.drop_duplicates()

    # =============================================================================
    # Imputing Training Data with NUll Values 
    # =============================================================================
    Training_Data['AGE_DISTRO']=Training_Data['AGE_DISTRO'].fillna('UNKNOWN')
    Training_Data['BABY_ECOM_R'] = Training_Data['BABY_ECOM_R'].fillna(11)
    Training_Data['BABY_ECOM_R_DECILE'] = Training_Data['BABY_ECOM_R_DECILE'].fillna(11)
    Training_Data['BABY_R_DECILE'] = Training_Data['BABY_R_DECILE'].fillna(11)
    Training_Data['BABY_R'] = Training_Data['BABY_R'].fillna(11)
    Training_Data['BABY_INSTORE_F_2Y'] = Training_Data['BABY_INSTORE_F_2Y'].fillna(11)
    Training_Data['BABY_OFFCOUPON_R_DECILE_2Y'] = Training_Data['BABY_OFFCOUPON_R_DECILE_2Y'].fillna(11)
    Training_Data['BABY_OFFCOUPON_R_2Y'] = Training_Data['BABY_OFFCOUPON_R_2Y'].fillna(11)
    Training_Data['BABY_ECOM_RFM_DECILE'] = Training_Data['BABY_ECOM_RFM_DECILE'].fillna(11)
    Training_Data['BABY_ONCOUPON_F'] = Training_Data['BABY_ONCOUPON_F'].fillna(11)
    Training_Data['BABY_ONCOUPON_R_DECILE'] = Training_Data['BABY_ONCOUPON_R_DECILE'].fillna(11)
    Training_Data['BABY_ONCOUPON_R'] = Training_Data['BABY_ONCOUPON_R'].fillna(11)
    Training_Data['CTS_ONCOUPON_M_2Y'] = Training_Data['CTS_ONCOUPON_M_2Y'].fillna(11)
    Training_Data['BBB_RFM_DECILE'] = Training_Data['BBB_RFM_DECILE'].fillna(11)
    Training_Data['BBB_INSTORE_F_DECILE_2Y'] = Training_Data['BBB_INSTORE_F_DECILE_2Y'].fillna(11)
    Training_Data['BBB_F_DECILE'] = Training_Data['BBB_F_DECILE'].fillna(11)
    Training_Data['BBB_R'] = Training_Data['BBB_R'].fillna(11)
    Training_Data['BABY_ECOM_F_DECILE'] = Training_Data['BABY_ECOM_F_DECILE'].fillna(11)
    Training_Data = Training_Data.fillna(0)
    
    # =============================================================================
    # Imputing Testing Data with NULL values
    # =============================================================================
    Testing_Data['AGE_DISTRO']=Testing_Data['AGE_DISTRO'].fillna('UNKNOWN')
    Testing_Data['BABY_ECOM_R'] = Testing_Data['BABY_ECOM_R'].fillna(11)
    Testing_Data['BABY_ECOM_R_DECILE'] = Testing_Data['BABY_ECOM_R_DECILE'].fillna(11)
    Testing_Data['BABY_R_DECILE'] = Testing_Data['BABY_R_DECILE'].fillna(11)
    Testing_Data['BABY_R'] = Testing_Data['BABY_R'].fillna(11)
    Testing_Data['BABY_INSTORE_F_2Y'] = Testing_Data['BABY_INSTORE_F_2Y'].fillna(11)
    Testing_Data['BABY_OFFCOUPON_R_DECILE_2Y'] = Testing_Data['BABY_OFFCOUPON_R_DECILE_2Y'].fillna(11)
    Testing_Data['BABY_OFFCOUPON_R_2Y'] = Testing_Data['BABY_OFFCOUPON_R_2Y'].fillna(11)
    Testing_Data['BABY_ECOM_RFM_DECILE'] = Testing_Data['BABY_ECOM_RFM_DECILE'].fillna(11)
    Testing_Data['BABY_ONCOUPON_F'] = Testing_Data['BABY_ONCOUPON_F'].fillna(11)
    Testing_Data['BABY_ONCOUPON_R_DECILE'] = Testing_Data['BABY_ONCOUPON_R_DECILE'].fillna(11)
    Testing_Data['BABY_ONCOUPON_R'] = Testing_Data['BABY_ONCOUPON_R'].fillna(11)
    Testing_Data['CTS_ONCOUPON_M_2Y'] = Testing_Data['CTS_ONCOUPON_M_2Y'].fillna(11)
    Testing_Data['BBB_RFM_DECILE'] = Testing_Data['BBB_RFM_DECILE'].fillna(11)
    Testing_Data['BBB_INSTORE_F_DECILE_2Y'] = Testing_Data['BBB_INSTORE_F_DECILE_2Y'].fillna(11)
    Testing_Data['BBB_F_DECILE'] = Testing_Data['BBB_F_DECILE'].fillna(11)
    Testing_Data['BBB_R'] = Testing_Data['BBB_R'].fillna(11)
    Testing_Data['BABY_ECOM_F_DECILE'] = Testing_Data['BABY_ECOM_F_DECILE'].fillna(11)
    Testing_Data = Testing_Data.fillna(0)
    
    # =============================================================================
    # Training Data -- Converting categorical values into numbers
    # =============================================================================
    values_1 = list(set(Training_Data['AGE_DISTRO']))
    enc_1 = LabelEncoder().fit(values_1)
    Training_Data["AGE_DISTRO"] = enc_1.transform(Training_Data["AGE_DISTRO"])
    
    values_2 = list(set(Training_Data['SEGMENTS']))
    enc_2 = LabelEncoder().fit(values_2)
    Training_Data["SEGMENTS"] = enc_2.transform(Training_Data["SEGMENTS"])

    # =============================================================================
    # Testing Data -- Converting categorical values into numbers
    # =============================================================================
    Testing_Data["AGE_DISTRO"] = enc_1.transform(Testing_Data["AGE_DISTRO"])
        
    # =============================================================================
    # combined models
    # =============================================================================
    #!pip install imbalanced-learn
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import ExtraTreesClassifier
    from sklearn.ensemble import RandomForestClassifier
    from imblearn.over_sampling import SMOTE
    sm = SMOTE(random_state=42)
    
    Training_Data['FirstTarget'] = Training_Data['SEGMENTS'].apply(lambda dat: 1 if dat in [4,7] else  0)
    
    X = Training_Data.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y = Training_Data['FirstTarget']
    
    X_oversample, y_oversample = sm.fit_resample(X, y)
    
    clf = RandomForestClassifier(n_estimators = 400,
    criterion = 'entropy',
     min_samples_split = 15,
     min_samples_leaf = 5,
     max_features = 'sqrt',
     max_depth = 15,
     bootstrap = False).fit(X_oversample, y_oversample)
    
    X = Testing_Data.drop(['CUSTOMER_ID'], axis=1)
    
    pred_class = clf.predict(X)
#    Predicted = pd.DataFrame()
    
    X['Predictions_first_model'] = pred_class
    lis1 = X[X['Predictions_first_model'] == 1].index
    lis2 = X[X['Predictions_first_model'] == 0].index
    
    data_in_firstmodel = Testing_Data[Testing_Data.index.isin(lis1)]
    data_in_secondmodel = Testing_Data[Testing_Data.index.isin(lis2)]
    
    first_X = data_in_firstmodel.drop(['CUSTOMER_ID'],axis=1)
    
    second_X = data_in_secondmodel.drop(['CUSTOMER_ID'],axis=1)
    
    print('Total shape of the test data:', X.shape)
    print('Data in the first model:',first_X.shape)
    print('Data in the second model:',second_X.shape)
    
    data_47 = Training_Data[Training_Data['SEGMENTS'].isin([7,4])]
    X_data_47 = data_47.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y_data_47 = data_47['SEGMENTS']
    X_data_47, y_data_47 = sm.fit_resample(X_data_47, y_data_47)
    y_data_47 = pd.get_dummies(y_data_47, prefix='Segments')
    
    Predicted_47 = pd.DataFrame()
    for i in range(0,9):
        if i in [4,7] :
            
            clf = ExtraTreesClassifier(n_estimators = 500,min_samples_split = 25).fit(X_data_47, y_data_47['Segments_'+str(i)])
            Predicted_47['Segments_'+str(i)] = list(clf.predict_proba(first_X))
    
    print('Data in the first model after predictions:',Predicted_47.shape)
    
            
    
    data_0123568 = Training_Data[Training_Data['SEGMENTS'].isin([0,1,2,3,5,6,8])]
    X_data_0123568 = data_0123568.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y_data_0123568 = data_0123568['SEGMENTS']        
    X_data_0123568, y_data_0123568 = sm.fit_resample(X_data_0123568, y_data_0123568)
    y_data_0123568 = pd.get_dummies(y_data_0123568, prefix='Segments')
    
    Predicted_0123568 = pd.DataFrame()
    for i in range(0,9):
        if i not in [4,7]:
            
            clf = ExtraTreesClassifier(n_estimators = 500,min_samples_split = 25).fit(X_data_0123568, y_data_0123568['Segments_'+str(i)])
            Predicted_0123568['Segments_'+str(i)] = list(clf.predict_proba(second_X))
    
    print('Data in the second model after predictions:', Predicted_0123568.shape)
    
    predict_final = pd.concat([Predicted_47,Predicted_0123568])
    predict_final.fillna('[0.0,0.0]',inplace=True)
    #predict_final.head()
    
    predict_final['Segments_0'] = predict_final['Segments_0'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_1'] = predict_final['Segments_1'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_2'] = predict_final['Segments_2'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_3'] = predict_final['Segments_3'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_4'] = predict_final['Segments_4'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_5'] = predict_final['Segments_5'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_6'] = predict_final['Segments_6'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_7'] = predict_final['Segments_7'].apply(lambda X:X[1]).astype('float')
    predict_final['Segments_8'] = predict_final['Segments_8'].apply(lambda X:X[1]).astype('float')
    
    predict_final['Predicted_Label_enc'] = list(predict_final.idxmax(axis=1).str[-1])
    predict_final['Max_Probability'] = predict_final.drop(['Predicted_Label_enc'],axis=1).max(axis=1)
    
    predict_final['Predicted_Label'] = list(enc_2.inverse_transform(list(predict_final['Predicted_Label_enc'].astype(int))))
    #predict_final.head()
    
    predict_final['CUSTOMER_ID'] = list(data_in_firstmodel['CUSTOMER_ID']) + list(data_in_secondmodel['CUSTOMER_ID'])
    
    predict_final[['CUSTOMER_ID','Predicted_Label']].to_csv("C:\\Users\\sk0759\\Desktop\\BCG Segmentation\\" + str(TEST) +"_preds.txt",sep = '|', index=False)
    return None

main('bcg_prospects_9')
