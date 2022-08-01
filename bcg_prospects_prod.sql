--2019 Data
drop table SK_cust_list if exists;
create table SK_cust_list as
select distinct x.CUSTOMER_ID, b.ADDRESS_ID
from
(
	select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2020 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2019 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2018 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
--		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2017 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
--		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2016 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2015 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2014 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2013 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2012 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2011 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2010 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2009 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2008 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2007 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID
--	  , sdm.TRANS_BOOKED_DT, sdm.POS_ITEM_SKU_NUM, sdm.ecom_order_source_cd
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2006 sdm -- 2019
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		) x
		join (select CUSTOMER_ID, ADDRESS_ID from edw_mcf_vw..CUSTOMER_CURR where CUSTOMER_ID > 0) b
on x.customer_id = b.customer_id
and x.CUSTOMER_ID not in (select distinct customer_id from sk_actives)
and x.CUSTOMER_ID not in (select distinct customer_id from sk_inactives)
and x.CUSTOMER_ID not in (select distinct customer_id from sk_lapsed)
distribute on (CUSTOMER_ID);


drop table sk_prospects if exists;
create table sk_prospects as
(
select 
xxx.*,
case when ages <17 then  'AGE_LESS_17'
when ages >=18 and ages <=38 then 'AGE_18_38' 
when ages >=39 and ages <=54 then 'AGE_39_54' 
when ages >=55 then 'AGE_ABOVE_55' end as AGE_DISTRO
from
(
select 
aaa.*,
bbb.PH_CREDEEM365D,
bbb.PH_CREDEEM548D,
bbb.PH_CREDEEM182D,
bbb.PH_CREDEEM730D,
bbb.PH_MREDEEM365D_PERC,
bbb.PH_REDEEM365D,
bbb.PH_REDEEM182D,
bbb.PH_MREDEEM365D,
bbb.PH_MREDEEM182D,
bbb.PH_MREDEEM730D_PERC,
bbb.PH_REDEEM548D,
bbb.PH_MREDEEM548D_PERC,
bbb.PH_MREDEEM730D,
bbb.PH_REDEEM730D,
bbb.PH_MREDEEM182D_PERC,
bbb.PH_MCPSALE730D,
bbb.PH_MCPSALE365D,
bbb.PH_MCPSALE548D,
bbb.PH_PREDEEM182D,
bbb.PH_MREDEEM548D,

ccc.BABY_ECOM_R,
ccc.BABY_ECOM_R_DECILE,
ccc.BABY_R_DECILE,
ccc.BABY_R,
ccc.BABY_INSTORE_F_2Y,
ccc.BABY_OFFCOUPON_R_DECILE_2Y,
ccc.BABY_OFFCOUPON_R_2Y,
ccc.BABY_ECOM_RFM_DECILE,
ccc.BABY_ONCOUPON_F,
ccc.BABY_ONCOUPON_R_DECILE,
ccc.BABY_ONCOUPON_R,
ccc.CTS_ONCOUPON_M_2Y,
ccc.BBB_RFM_DECILE,
ccc.BBB_INSTORE_F_DECILE_2Y,
ccc.BBB_F_DECILE,
ccc.BBB_R,
ccc.BABY_ECOM_F_DECILE,


ddd.NUM_DEPARTMENTS,
ddd.COUPON_TXN_DOLL_OFF_AMT,
ddd.COUPON_TXN_DOLL_OFF_TXNS,
ddd.COUPON_ITEM_PCT_OFF_ITEMS,
ddd.NUM_CLASSES,
ddd.NUM_ITEM_CATEGORIES,
ddd.COUPON_TXN_DOLL_OFF_ITEMS,
ddd.MKD_DISC_TXNS,
ddd.COUPON_ITEM_PCT_OFF_TXNS,
ddd.PCT_TXNS_ON_TXN_PCT_COUPON

from
(
select 
aa.CUSTOMER_ID,
aa.ADDRESS_ID,
A_A8600N_ADT_AGE_45_54_YES,
A_A8600N_ADT_AGE_FMLE_45_54_YES,
A_A8600N_ADT_AGE_25_34_YES,
A_A8600N_ADT_AGE_MALE_45_54_YES,
A_A8600N_ADT_AGE_MALE_25_34_YES,
A_A8479N_NET_WORTH_10K_25K
from
(
select distinct customer_id, address_id from SK_cust_list
) aa
join
ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DEMOGRAPHICS_2020P01 bb   --- change to latest tables
on aa.ADDRESS_ID =bb.ADDRESS_ID
) aaa

join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_PROMOHIST_2020P01 bbb   --- change to latest tables
on aaa.ADDRESS_ID = bbb.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_RFM_2020P01 ccc   --- change to latest tables
on aaa.ADDRESS_ID = ccc.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_ADS_2020P01 ddd   --- change to latest tables
on aaa.ADDRESS_ID = ddd.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DISTANCE_2020P01 fff   --- change to latest tables
on aaa.ADDRESS_ID = fff.ADDRESS_ID
where aaa.ADDRESS_ID is not null
) xxx
left join
(
SELECT customer_id, AGE_YR_AS_OF_2000 +20 as ages
  FROM edw_mcf_vw..cdg_info_age
  where AGE_YR_AS_OF_2000 is not null) yyy
on xxx.customer_id = yyy.customer_id
)

--select * from sk_prospects 
--where SUBSTR(CUSTOMER_ID,LENGTH(CUSTOMER_ID),1) in (9)