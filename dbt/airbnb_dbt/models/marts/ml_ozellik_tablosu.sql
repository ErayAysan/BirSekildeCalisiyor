with ilanlar as (
    select * from {{ ref('fct_ilan_performans') }}
),
ev_sahipleri as (
    select * from {{ ref('dim_ev_sahibi') }}
),
mahalleler as (
    select * from {{ ref('mart_mahalle_ozet') }}
)

select
    i.ilan_id,
    i.mahalle_grubu,
    i.oda_tipi,
    case
        when i.mulk_tipi in ('Ev', 'Daire', 'Müstakil sıra ev', 'Kondominyum') then i.mulk_tipi
        else 'Diğer'
    end as mulk_tipi,
    i.kapasite,
    coalesce(i.yatak_odasi_sayisi, 1) as yatak_odasi_sayisi,
    i.iptal_politikasi,
    e.super_ev_sahibi,
    m.bolge_medyan_geliri_usd,
    i.gecelik_fiyat_usd as hedef_fiyat_usd
from ilanlar i
left join ev_sahipleri e on i.ev_sahibi_id = e.ev_sahibi_id
left join mahalleler m on i.mahalle_grubu = m.mahalle_grubu