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
    Training_Data = pd.read_csv("//Data//Active_Customers.txt",sep='|',encoding='latin')
    
    # =============================================================================
    # Testing Data
    # =============================================================================
    Testing_Data = pd.read_csv("//Data//" +str(TEST)+".txt",sep='|',encoding='latin')
    
    # =============================================================================
    # Training Data Mainpulaiton
    # =============================================================================
    #Getting the category and dept based on highest spent on the last purchase
    C = Training_Data.groupby(['CUSTOMER_ID','SUB_DEPARTMENT_NAME'])['GROSS_SALES'].sum().rename('Total_purchase').reset_index()
    C['Max_purchase'] = C.groupby(['CUSTOMER_ID'])['Total_purchase'].transform('max')
    C = C[C['Total_purchase'] == C['Max_purchase']]
    C = C.sort_values('Max_purchase').groupby(['CUSTOMER_ID']).first().reset_index()
    C = C[['CUSTOMER_ID','SUB_DEPARTMENT_NAME']]
    C.columns = ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME_max_spent']
    C = C.drop_duplicates()
    
    #getting the total sales in the last trip
    Purchase_Total = Training_Data.groupby(['CUSTOMER_ID'])['GROSS_SALES'].sum().rename('Total_purchase').reset_index()
    Purchase_Total = Purchase_Total.drop_duplicates()
    
    #Getting the category and dept based on highest spent on the last purchase
    Training_Data['Max_purchase'] = Training_Data.groupby(['CUSTOMER_ID'])['GROSS_SALES'].transform('max')
    Training_Data = Training_Data[Training_Data['GROSS_SALES'] == Training_Data['Max_purchase']]
    Training_Data = Training_Data.sort_values('GROSS_SALES').groupby(['CUSTOMER_ID']).first().reset_index()
    Priced_SKU = Training_Data[['CUSTOMER_ID','DEPARTMENT_NAME','SUB_DEPARTMENT_NAME']].drop_duplicates()
    Priced_SKU.columns = ['CUSTOMER_ID','DEPARTMENT_NAME_priced_SKU','SUB_DEPARTMENT_NAME_priced_SKU']
    Priced_SKU = Priced_SKU.drop_duplicates()
    
    Training_Data.drop(['LAST_PURCHASE','LAST_PURCHASE_MONTH','HOUSEHOLD_EFFECTIVE_DATE', 'LAST_PURCHASE_DATE','POS_ITEM_SKU_NUM','CLASS_NAME','ITEM_CATEGORY_DESC','DEPARTMENT_NAME','SUB_DEPARTMENT_NAME','CLASS_NAME','GROSS_SALES','EMAIL_ADDRESS_ID','ADDRESS_ID','Max_purchase'],axis=1,inplace=True)
    
    data_1 = pd.merge(Training_Data,C,on='CUSTOMER_ID')
    data_2 = pd.merge(data_1,Priced_SKU,on='CUSTOMER_ID')
    data_3 = pd.merge(data_2,Purchase_Total,on='CUSTOMER_ID')
    data_3 = data_3.drop_duplicates()
    
    # =============================================================================
    # Testing Data Mainpulaiton
    # =============================================================================
    #Getting the category and dept based on highest spent on the last purchase
    Test_C = Testing_Data.groupby(['CUSTOMER_ID','SUB_DEPARTMENT_NAME'])['GROSS_SALES'].sum().rename('Total_purchase').reset_index()
    Test_C['Max_purchase'] = Test_C.groupby(['CUSTOMER_ID'])['Total_purchase'].transform('max')
    Test_C = Test_C[Test_C['Total_purchase'] == Test_C['Max_purchase']]
    Test_C = Test_C.sort_values('Max_purchase').groupby(['CUSTOMER_ID']).first().reset_index()
    Test_C = Test_C[['CUSTOMER_ID','SUB_DEPARTMENT_NAME']]
    Test_C.columns = ['CUSTOMER_ID', 'SUB_DEPARTMENT_NAME_max_spent']
    Test_C = Test_C.drop_duplicates()
    
    #getting the total sales in the last trip
    Purchase_Total_Test = Testing_Data.groupby(['CUSTOMER_ID'])['GROSS_SALES'].sum().rename('Total_purchase').reset_index()
    Purchase_Total_Test = Purchase_Total_Test.drop_duplicates()
    
    #Getting the category and dept based on highest spent on the last purchase
    Testing_Data['Max_purchase'] = Testing_Data.groupby(['CUSTOMER_ID'])['GROSS_SALES'].transform('max')
    Testing_Data = Testing_Data[Testing_Data['GROSS_SALES'] == Testing_Data['Max_purchase']]
    Testing_Data = Testing_Data.sort_values('GROSS_SALES').groupby(['CUSTOMER_ID']).first().reset_index()
    Priced_SKU_Test = Testing_Data[['CUSTOMER_ID','DEPARTMENT_NAME','SUB_DEPARTMENT_NAME']].drop_duplicates()
    Priced_SKU_Test.columns = ['CUSTOMER_ID','DEPARTMENT_NAME_priced_SKU','SUB_DEPARTMENT_NAME_priced_SKU']
    Priced_SKU_Test = Priced_SKU_Test.drop_duplicates()
    
    Testing_Data.drop(['POS_ITEM_SKU_NUM','CLASS_NAME','ITEM_CATEGORY_DESC','DEPARTMENT_NAME','SUB_DEPARTMENT_NAME','CLASS_NAME','GROSS_SALES','ADDRESS_ID','Max_purchase'],axis=1,inplace=True)
    
    data_1_Test = pd.merge(Testing_Data,Test_C,on='CUSTOMER_ID')
    data_2_Test = pd.merge(data_1_Test,Priced_SKU_Test,on='CUSTOMER_ID')
    data_3_Test = pd.merge(data_2_Test,Purchase_Total_Test,on='CUSTOMER_ID')
    data_3_Test = data_3_Test.drop_duplicates()
    
    # =============================================================================
    # Subsetting Training Data
    # =============================================================================
    Training_Data_v2 = data_3[['A_A8600N_ADT_AGE_45_54_YES',
    'A_A8600N_ADT_AGE_FMLE_45_54_YES',
    'A_A8600N_ADT_AGE_MALE_45_54_YES',
    'ECOM_ORDER_SOURCE_CD',
    'A_A8600N_ADT_AGE_25_34_YES',
    'PH_CREDEEM730D',
    'A_A8600N_ADT_AGE_MALE_25_34_YES',
    'PH_CREDEEM548D',
    'PH_MREDEEM730D_PERC',
    'PH_MREDEEM730D',
    'PH_REDEEM730D',
    'PH_MREDEEM548D_PERC',
    'PH_MREDEEM548D',
    'PH_REDEEM548D',
    'PH_CREDEEM365D',
    'PCT_SALES_ON_TXN_DOL_COUPON',
    'PH_MREDEEM365D_PERC',
    'PCT_TXN_DOL_COUPON_DEPTH',
    'PH_MCPSALE730D',
    'PH_MREDEEM365D',
    'PCT_ITEMS_ON_TXN_DOL_COUPON',
    'PH_REDEEM365D',
    'PH_MCPSALE548D',
    'PCT_TXNS_ON_TXN_DOL_COUPON',
    'PH_REDEEM182D',
    'PH_MREDEEM182D_PERC',
    'PH_CREDEEM182D',
    'PH_MREDEEM182D',
    'PCT_ANY_SAVINGS_DEPTH',
    'AGE_DISTRO',
    'A_AAP000447N_ASET_PRPN_DIS_INC',
    'BBB_MOST_SHOP_STR_DIST',
    'NET_MARGIN_PCT',
    'AVG_UNIT_PRICE',
    'MARGIN_PCT',
    'HOME_STORE_DISTANCE_NBR',
    'NET_AVG_UNIT_PRICE',
    'Total_purchase',
    'SUB_DEPARTMENT_NAME_priced_SKU',
    'A_A8600N_ADT_AGE_65_74_YES',
    'BBB_INSTORE_M_2Y',
    'PCT_ANY_COUPON_DEPTH',
    'AVG_SALES_PER_TXN',
    'AVG_NET_SALES_PER_TXN',
    'NET_MARGIN_AMT',
    'AVG_PURCHASE_CYCLE',
    'RECENCY',
    'AVG_TOTAL_ITEMS_PER_TXN',
    'A_A6686N_RFM_TOT_OFF_DLR_AMT',
    'A_A8588N_HM_SQR_FT',
    'SUB_DEPARTMENT_NAME_max_spent',
    'DEPARTMENT_NAME_priced_SKU',
    'PCT_SALES_ON_ANY_COUPON',
    'MARGIN_AMT',
    'BBB_R',
    'CUSTOMER_ID',
    'SEGMENTS'
    ]]
    
    # =============================================================================
    # Subsetting Testing Data
    # =============================================================================
    Testing_Data_v2 = data_3_Test[['A_A8600N_ADT_AGE_45_54_YES',
    'A_A8600N_ADT_AGE_FMLE_45_54_YES',
    'A_A8600N_ADT_AGE_MALE_45_54_YES',
    'ECOM_ORDER_SOURCE_CD',
    'A_A8600N_ADT_AGE_25_34_YES',
    'PH_CREDEEM730D',
    'A_A8600N_ADT_AGE_MALE_25_34_YES',
    'PH_CREDEEM548D',
    'PH_MREDEEM730D_PERC',
    'PH_MREDEEM730D',
    'PH_REDEEM730D',
    'PH_MREDEEM548D_PERC',
    'PH_MREDEEM548D',
    'PH_REDEEM548D',
    'PH_CREDEEM365D',
    'PCT_SALES_ON_TXN_DOL_COUPON',
    'PH_MREDEEM365D_PERC',
    'PCT_TXN_DOL_COUPON_DEPTH',
    'PH_MCPSALE730D',
    'PH_MREDEEM365D',
    'PCT_ITEMS_ON_TXN_DOL_COUPON',
    'PH_REDEEM365D',
    'PH_MCPSALE548D',
    'PCT_TXNS_ON_TXN_DOL_COUPON',
    'PH_REDEEM182D',
    'PH_MREDEEM182D_PERC',
    'PH_CREDEEM182D',
    'PH_MREDEEM182D',
    'PCT_ANY_SAVINGS_DEPTH',
    'AGE_DISTRO',
    'A_AAP000447N_ASET_PRPN_DIS_INC',
    'BBB_MOST_SHOP_STR_DIST',
    'NET_MARGIN_PCT',
    'AVG_UNIT_PRICE',
    'MARGIN_PCT',
    'HOME_STORE_DISTANCE_NBR',
    'NET_AVG_UNIT_PRICE',
    'Total_purchase',
    'SUB_DEPARTMENT_NAME_priced_SKU',
    'A_A8600N_ADT_AGE_65_74_YES',
    'BBB_INSTORE_M_2Y',
    'PCT_ANY_COUPON_DEPTH',
    'AVG_SALES_PER_TXN',
    'AVG_NET_SALES_PER_TXN',
    'NET_MARGIN_AMT',
    'AVG_PURCHASE_CYCLE',
    'RECENCY',
    'AVG_TOTAL_ITEMS_PER_TXN',
    'A_A6686N_RFM_TOT_OFF_DLR_AMT',
    'A_A8588N_HM_SQR_FT',
    'SUB_DEPARTMENT_NAME_max_spent',
    'DEPARTMENT_NAME_priced_SKU',
    'PCT_SALES_ON_ANY_COUPON',
    'MARGIN_AMT',
    'BBB_R',
    'CUSTOMER_ID',
    ]]
    
    # =============================================================================
    # Imputing Training Data with NUll Values 
    # =============================================================================
    Training_Data_v2.select_dtypes(include=['object']).columns
    Training_Data_v2['AGE_DISTRO'].fillna('UNKNOWN',inplace = True)
          
    Training_Data_v2['BBB_R'].fillna(11, inplace = True)
    Training_Data_v2['BBB_INSTORE_M_2Y'].fillna(11, inplace = True)
    Training_Data_v2.fillna(0, inplace = True)
    
    # =============================================================================
    # Imputing Testing Data with NULL values
    # =============================================================================
    Testing_Data_v2.select_dtypes(include=['object']).columns
    Testing_Data_v2['AGE_DISTRO'].fillna('UNKNOWN', inplace = True)
          
    Testing_Data_v2['BBB_R'].fillna(11, inplace = True)
    Testing_Data_v2['BBB_INSTORE_M_2Y'].fillna(11, inplace = True)
    Testing_Data_v2.fillna(0, inplace = True)
    
    # =============================================================================
    # Training Data -- Converting categorical values into numbers
    # =============================================================================
    values_1 = list(set(list(Training_Data_v2['ECOM_ORDER_SOURCE_CD']) + list(Testing_Data_v2['ECOM_ORDER_SOURCE_CD'])))
    enc_1 = LabelEncoder().fit(values_1)
    Training_Data_v2["ECOM_ORDER_SOURCE_CD"] = enc_1.transform(Training_Data_v2["ECOM_ORDER_SOURCE_CD"])
    
    values_2 = list(set(Training_Data_v2['AGE_DISTRO']))
    enc_2 = LabelEncoder().fit(values_2)
    Training_Data_v2["AGE_DISTRO"] = enc_2.transform(Training_Data_v2["AGE_DISTRO"])
    
    values_3 = list(set(Training_Data_v2['SEGMENTS']))
    enc_3 = LabelEncoder().fit(values_3)
    Training_Data_v2["SEGMENTS"] = enc_3.transform(Training_Data_v2["SEGMENTS"])
    
    
    values_4 = list(set(list(Training_Data_v2['SUB_DEPARTMENT_NAME_max_spent']) + list(Testing_Data_v2['SUB_DEPARTMENT_NAME_max_spent'])))
    enc_4 = LabelEncoder().fit(values_4)
    Training_Data_v2['SUB_DEPARTMENT_NAME_max_spent'] = enc_4.transform(Training_Data_v2['SUB_DEPARTMENT_NAME_max_spent'])
    
    
    values_5 = list(set(list(Training_Data_v2['DEPARTMENT_NAME_priced_SKU']) + list(Testing_Data_v2['DEPARTMENT_NAME_priced_SKU'])))
    enc_5 = LabelEncoder().fit(values_5)
    Training_Data_v2['DEPARTMENT_NAME_priced_SKU'] = enc_5.transform(Training_Data_v2['DEPARTMENT_NAME_priced_SKU'])
                                
                                
    values_6 = list(set(list(Training_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU']) + list(Testing_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU'])))
    enc_6 = LabelEncoder().fit(values_6)
    Training_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU'] = enc_6.transform(Training_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU'])
    
    # =============================================================================
    # Testing Data -- Converting categorical values into numbers
    # =============================================================================
    Testing_Data_v2["ECOM_ORDER_SOURCE_CD"] = enc_1.transform(Testing_Data_v2["ECOM_ORDER_SOURCE_CD"])
    Testing_Data_v2["AGE_DISTRO"] = enc_2.transform(Testing_Data_v2["AGE_DISTRO"])
    #Testing_Data_v2["SEGMENTS"] = enc_3.transform(Testing_Data_v2["SEGMENTS"])
    Testing_Data_v2['SUB_DEPARTMENT_NAME_max_spent'] = enc_4.transform(Testing_Data_v2['SUB_DEPARTMENT_NAME_max_spent'])
    Testing_Data_v2['DEPARTMENT_NAME_priced_SKU'] = enc_5.transform(Testing_Data_v2['DEPARTMENT_NAME_priced_SKU'])
    Testing_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU'] = enc_6.transform(Testing_Data_v2['SUB_DEPARTMENT_NAME_priced_SKU'])
    
    # =============================================================================
    # combined models
    # =============================================================================
    #!pip install imbalanced-learn
    from sklearn.model_selection import train_test_split
    from sklearn.ensemble import ExtraTreesClassifier
    from sklearn.ensemble import RandomForestClassifier
    from imblearn.over_sampling import SMOTE
    sm = SMOTE(random_state=42)
    
    Training_Data_v2['FirstTarget'] = Training_Data_v2['SEGMENTS'].apply(lambda dat: 1 if dat in [4,7] else  0)
    
    X = Training_Data_v2.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y = Training_Data_v2['FirstTarget']
    
    X_oversample, y_oversample = sm.fit_resample(X, y)
    
    clf = RandomForestClassifier(n_estimators = 400,
    criterion = 'entropy',
     min_samples_split = 15,
     min_samples_leaf = 5,
     max_features = 'sqrt',
     max_depth = 15,
     bootstrap = False).fit(X_oversample, y_oversample)
    
    X = Testing_Data_v2.drop(['CUSTOMER_ID'], axis=1)
    
    pred_class = clf.predict(X)
    Predicted = pd.DataFrame()
    
    X['Predictions_first_model'] = pred_class
    lis1 = X[X['Predictions_first_model'] == 1].index
    lis2 = X[X['Predictions_first_model'] == 0].index
    
    data_in_firstmodel = Testing_Data_v2[Testing_Data_v2.index.isin(lis1)]
    data_in_secondmodel = Testing_Data_v2[Testing_Data_v2.index.isin(lis2)]
    
    first_X = data_in_firstmodel.drop(['CUSTOMER_ID'],axis=1)
    
    second_X = data_in_secondmodel.drop(['CUSTOMER_ID'],axis=1)
    
    print('Total shape of the test data:', X.shape)
    print('Data in the first model:',first_X.shape)
    print('Data in the second model:',second_X.shape)
    
    data_47 = Training_Data_v2[Training_Data_v2['SEGMENTS'].isin([7,4])]
    X_data_47 = data_47.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y_data_47 = data_47['SEGMENTS']
    X_data_47, y_data_47 = sm.fit_resample(X_data_47, y_data_47)
    y_data_47 = pd.get_dummies(y_data_47, prefix='Segments')
    
    Predicted_47 = pd.DataFrame()
    for i in range(0,9):
        if i in [4,7] :
            
            clf = ExtraTreesClassifier(n_estimators = 250,max_depth = 25).fit(X_data_47, y_data_47['Segments_'+str(i)])
            Predicted_47['Segments_'+str(i)] = list(clf.predict_proba(first_X))
    
    print('Data in the first model after predictions:',Predicted_47.shape)
    
            
    
    data_0123568 = Training_Data_v2[Training_Data_v2['SEGMENTS'].isin([0,1,2,3,5,6,8])]
    X_data_0123568 = data_0123568.drop(['CUSTOMER_ID','SEGMENTS','FirstTarget'], axis=1)
    y_data_0123568 = data_0123568['SEGMENTS']        
    X_data_0123568, y_data_0123568 = sm.fit_resample(X_data_0123568, y_data_0123568)
    y_data_0123568 = pd.get_dummies(y_data_0123568, prefix='Segments')
    
    Predicted_0123568 = pd.DataFrame()
    for i in range(0,9):
        if i not in [4,7]:
            
            clf = ExtraTreesClassifier(n_estimators = 250,max_depth = 25).fit(X_data_0123568, y_data_0123568['Segments_'+str(i)])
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
    
    predict_final['Predicted_Label'] = list(enc_3.inverse_transform(list(predict_final['Predicted_Label_enc'].astype(int))))
    #predict_final.head()
    
    predict_final['CUSTOMER_ID'] = list(data_in_firstmodel['CUSTOMER_ID']) + list(data_in_secondmodel['CUSTOMER_ID'])
    
    predict_final[['CUSTOMER_ID','Predicted_Label']].to_csv("//Results//" + str(TEST) +"_preds.txt",sep = '|', index=False)
    return None

main('Actives')
main('Inactives')
main('Lapsed')