"""Genius Academy walkthroughs for past problems, keyed by bank record id."""
from .aime_2025 import W as _aime_2025
from .aime_2024 import W as _aime_2024
from .problems_aime import P as _p_aime
from .aime_2023 import W as _a23_w, P as _a23_p
from .imo_2019_2024 import W as _imo_w, P as _imo_p
from .aime_2022 import W as _a22_w, P as _a22_p
from .aime_2021 import W as _a21_w, P as _a21_p
from .aime_2020 import W as _a20_w, P as _a20_p
from .aime_2019 import W as _a19_w, P as _a19_p
from .aime_2018 import W as _a18_w, P as _a18_p
from .aime_2017 import W as _a17_w, P as _a17_p
from .aime_2016 import W as _a16_w, P as _a16_p
from .aime_2015 import W as _a15_w, P as _a15_p
from .aime_2014 import W as _a14_w, P as _a14_p
from .aime_2013 import W as _a13_w, P as _a13_p
from .aime_2012 import W as _a12_w, P as _a12_p
from .aime_2011 import W as _a11_w, P as _a11_p
from .aime_2010 import W as _a10_w, P as _a10_p
from .aime_2009 import W as _a09_w, P as _a09_p
from .aime_2008 import W as _a08_w, P as _a08_p
from .aime_2007 import W as _a07_w, P as _a07_p
from .aime_2006 import W as _a06_w, P as _a06_p
from .aime_2005 import W as _a05_w, P as _a05_p
from .aime_2004 import W as _a04_w, P as _a04_p
from .aime_2003 import W as _a03_w, P as _a03_p
from .aime_2002 import W as _a02_w, P as _a02_p
from .aime_2001 import W as _a01_w, P as _a01_p
from .aime_2000 import W as _a00_w, P as _a00_p
from .aime_1999 import W as _a99_w, P as _a99_p
from .aime_1998 import W as _a98_w, P as _a98_p
from .aime_1997 import W as _a97_w, P as _a97_p
from .aime_1996 import W as _a96_w, P as _a96_p
from .aime_1995 import W as _a95_w, P as _a95_p
from .amc12_2000 import W as _m00_w, P as _m00_p
from .amc12_2001 import W as _m01_w, P as _m01_p
from .amc12_2002a import W as _m02a_w, P as _m02a_p
from .amc12_2002b import W as _m02b_w, P as _m02b_p
from .amc12_2003a import W as _m03a_w, P as _m03a_p
from .amc12_2003b import W as _m03b_w, P as _m03b_p
from .cses_dp import W as _csdp_w, P as _csdp_p
from .amc12_2004a import W as _m04a_w, P as _m04a_p
from .amc12_2004b import W as _m04b_w, P as _m04b_p
from .amc12_2005a import W as _m05a_w, P as _m05a_p
from .amc12_2005b import W as _m05b_w, P as _m05b_p
from .cses_intro import W as _csin_w, P as _csin_p
from .cses_sorting import W as _csso_w, P as _csso_p
from .amc12_2006a import W as _m06a_w, P as _m06a_p
from .amc12_2006b import W as _m06b_w, P as _m06b_p
from .amc12_2007a import W as _m07a_w, P as _m07a_p
from .amc12_2007b import W as _m07b_w, P as _m07b_p
from .ipho_a import W as _ipa_w, P as _ipa_p
from .ipho_b import W as _ipb_w, P as _ipb_p
from .ipho_c import W as _ipc_w, P as _ipc_p
from .ipho_early import W as _ipe_w, P as _ipe_p
from .ipho_70s import W as _ip7_w, P as _ip7_p
from .ipho_1979 import W as _ip79_w, P as _ip79_p
from .ipho_1980s import W as _ip8_w, P as _ip8_p
from .ipho_1990s import W as _ip9_w, P as _ip9_p
from .ipho_2010s import W as _ip10_w, P as _ip10_p
from .amc12_2008a import W as _m08a_w, P as _m08a_p
from .amc12_2008b import W as _m08b_w, P as _m08b_p
from .amc12_2009a import W as _m09a_w, P as _m09a_p
from .amc12_2009b import W as _m09b_w, P as _m09b_p
from .amc12_2010a import W as _m10a_w, P as _m10a_p
from .amc12_2010b import W as _m10b_w, P as _m10b_p
from .amc12_2011a import W as _m11a_w, P as _m11a_p
from .amc12_2011b import W as _m11b_w, P as _m11b_p
from .amc12_2012a import W as _m12a_w, P as _m12a_p
from .amc12_2012b import W as _m12b_w, P as _m12b_p
from .amc12_2013a import W as _m13a_w, P as _m13a_p
from .amc12_2013b import W as _m13b_w, P as _m13b_p
from .amc12_2014a import W as _m14a_w, P as _m14a_p
from .amc12_2014b import W as _m14b_w, P as _m14b_p
from .amc12_2015a import W as _m15a_w, P as _m15a_p
from .amc12_2015b import W as _m15b_w, P as _m15b_p
from .amc12_2016a import W as _m16a_w, P as _m16a_p
from .amc12_2016b import W as _m16b_w, P as _m16b_p
from .amc12_2017a import W as _m17a_w, P as _m17a_p
from .amc12_2017b import W as _m17b_w, P as _m17b_p
from .amc12_2018a import W as _m18a_w, P as _m18a_p
from .amc12_2018b import W as _m18b_w, P as _m18b_p
from .amc12_2019a import W as _m19a_w, P as _m19a_p
from .amc12_2019b import W as _m19b_w, P as _m19b_p
from .amc12_2020a import W as _m20a_w, P as _m20a_p
from .amc12_2020b import W as _m20b_w, P as _m20b_p
from .amc12_2022a import W as _m22a_w, P as _m22a_p
from .amc12_2022b import W as _m22b_w, P as _m22b_p
from .amc12_2023a import W as _m23a_w, P as _m23a_p
from .amc12_2023b import W as _m23b_w, P as _m23b_p
from .amc12_2024a import W as _m24a_w, P as _m24a_p
from .amc12_2024b import W as _m24b_w, P as _m24b_p
from .amc12_2025a import W as _m25a_w, P as _m25a_p

WALKTHROUGHS = {**_aime_2025, **_aime_2024, **_imo_w, **_a23_w, **_a22_w, **_a21_w, **_a20_w, **_a19_w, **_a18_w, **_a17_w, **_a16_w, **_a15_w, **_a14_w, **_a13_w, **_a12_w, **_a11_w, **_a10_w, **_a09_w, **_a08_w, **_a07_w, **_a06_w, **_a05_w, **_a04_w, **_a03_w, **_a02_w, **_a01_w, **_a00_w, **_a99_w, **_a98_w, **_a97_w, **_a96_w, **_a95_w, **_m00_w, **_m01_w, **_m02a_w, **_m02b_w, **_m03a_w, **_m03b_w, **_csdp_w, **_m04a_w, **_m04b_w, **_m05a_w, **_m05b_w, **_csin_w, **_csso_w, **_m06a_w, **_m06b_w, **_m07a_w, **_m07b_w, **_ipa_w, **_ipb_w, **_ipc_w, **_ipe_w, **_ip7_w, **_ip79_w, **_ip8_w, **_ip9_w, **_ip10_w, **_m08a_w, **_m08b_w, **_m09a_w, **_m09b_w, **_m10a_w, **_m10b_w, **_m11a_w, **_m11b_w, **_m12a_w, **_m12b_w, **_m13a_w, **_m13b_w, **_m14a_w, **_m14b_w, **_m15a_w, **_m15b_w, **_m16a_w, **_m16b_w, **_m17a_w, **_m17b_w, **_m18a_w, **_m18b_w, **_m19a_w, **_m19b_w, **_m20a_w, **_m20b_w, **_m22a_w, **_m22b_w, **_m23a_w, **_m23b_w, **_m24a_w, **_m24b_w, **_m25a_w}

# Our own restatements of past problems, keyed by record id.
PROBLEMS = {**_p_aime, **_imo_p, **_a23_p, **_a22_p, **_a21_p, **_a20_p, **_a19_p, **_a18_p, **_a17_p, **_a16_p, **_a15_p, **_a14_p, **_a13_p, **_a12_p, **_a11_p, **_a10_p, **_a09_p, **_a08_p, **_a07_p, **_a06_p, **_a05_p, **_a04_p, **_a03_p, **_a02_p, **_a01_p, **_a00_p, **_a99_p, **_a98_p, **_a97_p, **_a96_p, **_a95_p, **_m00_p, **_m01_p, **_m02a_p, **_m02b_p, **_m03a_p, **_m03b_p, **_csdp_p, **_m04a_p, **_m04b_p, **_m05a_p, **_m05b_p, **_csin_p, **_csso_p, **_m06a_p, **_m06b_p, **_m07a_p, **_m07b_p, **_ipa_p, **_ipb_p, **_ipc_p, **_ipe_p, **_ip7_p, **_ip79_p, **_ip8_p, **_ip9_p, **_ip10_p, **_m08a_p, **_m08b_p, **_m09a_p, **_m09b_p, **_m10a_p, **_m10b_p, **_m11a_p, **_m11b_p, **_m12a_p, **_m12b_p, **_m13a_p, **_m13b_p, **_m14a_p, **_m14b_p, **_m15a_p, **_m15b_p, **_m16a_p, **_m16b_p, **_m17a_p, **_m17b_p, **_m18a_p, **_m18b_p, **_m19a_p, **_m19b_p, **_m20a_p, **_m20b_p, **_m22a_p, **_m22b_p, **_m23a_p, **_m23b_p, **_m24a_p, **_m24b_p, **_m25a_p}
