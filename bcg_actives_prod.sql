--Active customers
create table sk_actives as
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
bbb.PH_CREDEEM730D,
bbb.PH_CREDEEM548D,
bbb.PH_MREDEEM730D_PERC,
bbb.PH_MREDEEM730D,
bbb.PH_REDEEM730D,
bbb.PH_MREDEEM548D_PERC,
bbb.PH_MREDEEM548D,
bbb.PH_REDEEM548D,
bbb.PH_CREDEEM365D,
ddd.PCT_SALES_ON_TXN_DOL_COUPON,
bbb.PH_MREDEEM365D_PERC,
ddd.PCT_TXN_DOL_COUPON_DEPTH,
bbb.PH_MCPSALE730D,
bbb.PH_MREDEEM365D,
ddd.PCT_ITEMS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM365D,
bbb.PH_MCPSALE548D,
ddd.PCT_TXNS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM182D,
bbb.PH_MREDEEM182D_PERC,
bbb.PH_CREDEEM182D,
bbb.PH_MREDEEM182D,
ddd.PCT_ANY_SAVINGS_DEPTH,
fff.BBB_MOST_SHOP_STR_DIST,
fff.HOME_STORE_DISTANCE_NBR,
ddd.NET_MARGIN_PCT,
ddd.AVG_UNIT_PRICE,
ddd.MARGIN_PCT,
ddd.NET_AVG_UNIT_PRICE,
ccc.BBB_INSTORE_M_2Y,
ddd.PCT_ANY_COUPON_DEPTH,
ddd.AVG_SALES_PER_TXN,
ddd.AVG_NET_SALES_PER_TXN,
ddd.NET_MARGIN_AMT,
ddd.AVG_PURCHASE_CYCLE,
ddd.RECENCY,
ddd.AVG_TOTAL_ITEMS_PER_TXN,
ddd.PCT_SALES_ON_ANY_COUPON,
ddd.MARGIN_AMT,
ccc.BBB_R
from
(
select 
aa.CUSTOMER_ID,
aa.ADDRESS_ID,
aa.TRANS_BOOKED_DT,
aa.GROSS_SALES,
aa.ECOM_ORDER_SOURCE_CD,
aa.POS_ITEM_SKU_NUM,
aa.ITEM_CATEGORY_DESC,
aa.DEPARTMENT_NAME,
aa.SUB_DEPARTMENT_NAME,
aa.CLASS_NAME,
bb.A_A8600N_ADT_AGE_45_54_YES,
bb.A_A8600N_ADT_AGE_FMLE_45_54_YES,
bb.A_A8600N_ADT_AGE_MALE_45_54_YES,
bb.A_A8600N_ADT_AGE_25_34_YES,
bb.A_A8600N_ADT_AGE_MALE_25_34_YES,
bb.A_AAP000447N_ASET_PRPN_DIS_INC,
bb.A_A8600N_ADT_AGE_65_74_YES,
bb.A_A6686N_RFM_TOT_OFF_DLR_AMT,
bb.A_A8588N_HM_SQR_FT
from
(
select distinct
CUSTOMER_ID,
ADDRESS_ID, 
POS_ITEM_SKU_NUM,
GROSS_SALES,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
ITEM_CATEGORY_DESC, 
DEPARTMENT_NAME, 
SUB_DEPARTMENT_NAME, 
CLASS_NAME
from
(select 
CUSTOMER_ID,
ADDRESS_ID,
POS_ITEM_SKU_NUM,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
GROSS_SALES
from
(
select 
*,
rank() over(partition by CUSTOMER_ID order by TRANS_BOOKED_DT desc) as rn
from
(
select x.CUSTOMER_ID,B.ADDRESS_ID, x.POS_ITEM_SKU_NUM, x.TRANS_BOOKED_DT, x.TRANS_ID, x.ECOM_ORDER_SOURCE_CD, x.GROSS_SALES
from
(
	select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2019 sdm -- last year
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2020 sdm -- current year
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
where TRANS_BOOKED_DT between '2019-03-01 00:00:00' and '2020-02-29 00:00:00' --- going back one year from last month
) y
) z
where rn = 1
) a
join
(
select ITEM_SKU_NUM, ITEM_CATEGORY_DESC, DEPARTMENT_NAME, SUB_DEPARTMENT_NAME, CLASS_NAME from SALES_DATAMART_VW..product_sku
where MERCH_CONCEPT_FORMAT_ID=1
) b
on a.POS_ITEM_SKU_NUM = b.ITEM_SKU_NUM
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



--Inactive customers
select count(distinct customer_id) from sk_inactives

create table sk_inactives as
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
bbb.PH_CREDEEM730D,
bbb.PH_CREDEEM548D,
bbb.PH_MREDEEM730D_PERC,
bbb.PH_MREDEEM730D,
bbb.PH_REDEEM730D,
bbb.PH_MREDEEM548D_PERC,
bbb.PH_MREDEEM548D,
bbb.PH_REDEEM548D,
bbb.PH_CREDEEM365D,
ddd.PCT_SALES_ON_TXN_DOL_COUPON,
bbb.PH_MREDEEM365D_PERC,
ddd.PCT_TXN_DOL_COUPON_DEPTH,
bbb.PH_MCPSALE730D,
bbb.PH_MREDEEM365D,
ddd.PCT_ITEMS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM365D,
bbb.PH_MCPSALE548D,
ddd.PCT_TXNS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM182D,
bbb.PH_MREDEEM182D_PERC,
bbb.PH_CREDEEM182D,
bbb.PH_MREDEEM182D,
ddd.PCT_ANY_SAVINGS_DEPTH,
fff.BBB_MOST_SHOP_STR_DIST,
fff.HOME_STORE_DISTANCE_NBR,
ddd.NET_MARGIN_PCT,
ddd.AVG_UNIT_PRICE,
ddd.MARGIN_PCT,
ddd.NET_AVG_UNIT_PRICE,
ccc.BBB_INSTORE_M_2Y,
ddd.PCT_ANY_COUPON_DEPTH,
ddd.AVG_SALES_PER_TXN,
ddd.AVG_NET_SALES_PER_TXN,
ddd.NET_MARGIN_AMT,
ddd.AVG_PURCHASE_CYCLE,
ddd.RECENCY,
ddd.AVG_TOTAL_ITEMS_PER_TXN,
ddd.PCT_SALES_ON_ANY_COUPON,
ddd.MARGIN_AMT,
ccc.BBB_R
from
(
select 
aa.CUSTOMER_ID,
aa.ADDRESS_ID,
aa.TRANS_BOOKED_DT,
aa.GROSS_SALES,
aa.ECOM_ORDER_SOURCE_CD,
aa.POS_ITEM_SKU_NUM,
aa.ITEM_CATEGORY_DESC,
aa.DEPARTMENT_NAME,
aa.SUB_DEPARTMENT_NAME,
aa.CLASS_NAME,
bb.A_A8600N_ADT_AGE_45_54_YES,
bb.A_A8600N_ADT_AGE_FMLE_45_54_YES,
bb.A_A8600N_ADT_AGE_MALE_45_54_YES,
bb.A_A8600N_ADT_AGE_25_34_YES,
bb.A_A8600N_ADT_AGE_MALE_25_34_YES,
bb.A_AAP000447N_ASET_PRPN_DIS_INC,
bb.A_A8600N_ADT_AGE_65_74_YES,
bb.A_A6686N_RFM_TOT_OFF_DLR_AMT,
bb.A_A8588N_HM_SQR_FT
from
(
select distinct
CUSTOMER_ID,
ADDRESS_ID, 
POS_ITEM_SKU_NUM,
GROSS_SALES,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
ITEM_CATEGORY_DESC, 
DEPARTMENT_NAME, 
SUB_DEPARTMENT_NAME, 
CLASS_NAME
from
(select 
CUSTOMER_ID,
ADDRESS_ID,
POS_ITEM_SKU_NUM,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
GROSS_SALES
from
(
select 
*,
rank() over(partition by CUSTOMER_ID order by TRANS_BOOKED_DT desc) as rn
from
(
select x.CUSTOMER_ID,B.ADDRESS_ID, x.POS_ITEM_SKU_NUM, x.TRANS_BOOKED_DT, x.TRANS_ID, x.ECOM_ORDER_SOURCE_CD, x.GROSS_SALES
from
(
	select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2018 sdm -- 2nd last year
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2019 sdm -- last year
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
where TRANS_BOOKED_DT between '2018-03-01 00:00:00' and '2019-02-28 00:00:00' --- going one year back from the actives window
and x.customer_id not in 
(select distinct customer_id from sk_actives) -- actives window
) y
) z
where rn = 1
) a
join
(
select ITEM_SKU_NUM, ITEM_CATEGORY_DESC, DEPARTMENT_NAME, SUB_DEPARTMENT_NAME, CLASS_NAME from SALES_DATAMART_VW..product_sku
where MERCH_CONCEPT_FORMAT_ID=1
) b
on a.POS_ITEM_SKU_NUM = b.ITEM_SKU_NUM
) aa
join
ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DEMOGRAPHICS_2020P01 bb
on aa.ADDRESS_ID =bb.ADDRESS_ID
) aaa

join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_PROMOHIST_2020P01 bbb
on aaa.ADDRESS_ID = bbb.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_RFM_2020P01 ccc
on aaa.ADDRESS_ID = ccc.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_ADS_2020P01 ddd
on aaa.ADDRESS_ID = ddd.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DISTANCE_2020P01 fff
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


--Lapsed customers
select count(distinct customer_id) from sk_lapsed

create table sk_lapsed as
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
bbb.PH_CREDEEM730D,
bbb.PH_CREDEEM548D,
bbb.PH_MREDEEM730D_PERC,
bbb.PH_MREDEEM730D,
bbb.PH_REDEEM730D,
bbb.PH_MREDEEM548D_PERC,
bbb.PH_MREDEEM548D,
bbb.PH_REDEEM548D,
bbb.PH_CREDEEM365D,
ddd.PCT_SALES_ON_TXN_DOL_COUPON,
bbb.PH_MREDEEM365D_PERC,
ddd.PCT_TXN_DOL_COUPON_DEPTH,
bbb.PH_MCPSALE730D,
bbb.PH_MREDEEM365D,
ddd.PCT_ITEMS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM365D,
bbb.PH_MCPSALE548D,
ddd.PCT_TXNS_ON_TXN_DOL_COUPON,
bbb.PH_REDEEM182D,
bbb.PH_MREDEEM182D_PERC,
bbb.PH_CREDEEM182D,
bbb.PH_MREDEEM182D,
ddd.PCT_ANY_SAVINGS_DEPTH,
fff.BBB_MOST_SHOP_STR_DIST,
fff.HOME_STORE_DISTANCE_NBR,
ddd.NET_MARGIN_PCT,
ddd.AVG_UNIT_PRICE,
ddd.MARGIN_PCT,
ddd.NET_AVG_UNIT_PRICE,
ccc.BBB_INSTORE_M_2Y,
ddd.PCT_ANY_COUPON_DEPTH,
ddd.AVG_SALES_PER_TXN,
ddd.AVG_NET_SALES_PER_TXN,
ddd.NET_MARGIN_AMT,
ddd.AVG_PURCHASE_CYCLE,
ddd.RECENCY,
ddd.AVG_TOTAL_ITEMS_PER_TXN,
ddd.PCT_SALES_ON_ANY_COUPON,
ddd.MARGIN_AMT,
ccc.BBB_R
from
(
select 
aa.CUSTOMER_ID,
aa.ADDRESS_ID,
aa.TRANS_BOOKED_DT,
aa.GROSS_SALES,
aa.ECOM_ORDER_SOURCE_CD,
aa.POS_ITEM_SKU_NUM,
aa.ITEM_CATEGORY_DESC,
aa.DEPARTMENT_NAME,
aa.SUB_DEPARTMENT_NAME,
aa.CLASS_NAME,
bb.A_A8600N_ADT_AGE_45_54_YES,
bb.A_A8600N_ADT_AGE_FMLE_45_54_YES,
bb.A_A8600N_ADT_AGE_MALE_45_54_YES,
bb.A_A8600N_ADT_AGE_25_34_YES,
bb.A_A8600N_ADT_AGE_MALE_25_34_YES,
bb.A_AAP000447N_ASET_PRPN_DIS_INC,
bb.A_A8600N_ADT_AGE_65_74_YES,
bb.A_A6686N_RFM_TOT_OFF_DLR_AMT,
bb.A_A8588N_HM_SQR_FT
from
(
select distinct
CUSTOMER_ID,
ADDRESS_ID, 
POS_ITEM_SKU_NUM,
GROSS_SALES,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
ITEM_CATEGORY_DESC, 
DEPARTMENT_NAME, 
SUB_DEPARTMENT_NAME, 
CLASS_NAME
from
(select 
CUSTOMER_ID,
ADDRESS_ID,
POS_ITEM_SKU_NUM,
TRANS_BOOKED_DT,
ECOM_ORDER_SOURCE_CD,
GROSS_SALES
from
(
select 
*,
rank() over(partition by CUSTOMER_ID order by TRANS_BOOKED_DT desc) as rn
from
(
select x.CUSTOMER_ID,B.ADDRESS_ID, x.POS_ITEM_SKU_NUM, x.TRANS_BOOKED_DT, x.TRANS_ID, x.ECOM_ORDER_SOURCE_CD, x.GROSS_SALES
from
(
	select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2016 sdm -- 4th last year
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2017 sdm -- 3rd last year
	  inner join EDW_MCF_VW..CUSTOMER_TXN_XREF xref
	  on sdm.TRANS_ID = xref.TRANS_ID
	  inner join EDW_MCF_VW..CUSTOMER_CURR cc 
	  on xref.CUSTOMER_ID = cc.CUSTOMER_ID
	  where sdm.CONCEPT_FORMAT_ID = 1  
--	  	and sdm.ecom_order_source_cd = 'BBB'
		and SALES_TRANS_TYPE_CD IN ('S','M')
		and xref.CUSTOMER_ID > 0
		
union		
		select distinct xref.CUSTOMER_ID, sdm.POS_ITEM_SKU_NUM, sdm.TRANS_BOOKED_DT, sdm.TRANS_ID,sdm.ECOM_ORDER_SOURCE_CD, sdm.GROSS_SALES
	  from SALES_DATAMART_VW..SDM_SALES_TXN_LINE_2018 sdm -- 2nd last year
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
where TRANS_BOOKED_DT between '2016-03-01 00:00:00' and '2018-02-28 00:00:00' --- going 2 years back from the inactives window
and x.customer_id not in 
(select distinct customer_id from sk_actives)
 -- actives window
and x.customer_id not in 
(select distinct customer_id from sk_inactives) --inactives window
) y
) z
where rn = 1
) a
join
(
select ITEM_SKU_NUM, ITEM_CATEGORY_DESC, DEPARTMENT_NAME, SUB_DEPARTMENT_NAME, CLASS_NAME from SALES_DATAMART_VW..product_sku
where MERCH_CONCEPT_FORMAT_ID=1
) b
on a.POS_ITEM_SKU_NUM = b.ITEM_SKU_NUM
) aa
join
ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DEMOGRAPHICS_2020P01 bb
on aa.ADDRESS_ID =bb.ADDRESS_ID
) aaa

join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_PROMOHIST_2020P01 bbb
on aaa.ADDRESS_ID = bbb.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_RFM_2020P01 ccc
on aaa.ADDRESS_ID = ccc.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_ADS_2020P01 ddd
on aaa.ADDRESS_ID = ddd.ADDRESS_ID
join ANALYTICS_MODEL_VW.PRODMODEL_BATCH.MF_ADDR_DISTANCE_2020P01 fff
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
