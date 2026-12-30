select 1
from (select count(*) as n from {{ ref('ml_ozellik_tablosu') }}) a,
     (select count(*) as n from {{ ref('fct_ilan_performans') }}) b
where a.n != b.n