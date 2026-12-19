
# SOTM 1.0.0 - experimental host allocator
CUTS = globals().get("CUTS", {})
CUTS['196339c0bade07c3b11aa8c2646d8183'] = [
    (0xa5baf4, '2d000094', '1f2003d5',
     'Skip FMallocBinned3 constructor'),
]

OBS = globals().get("OBS", {})
OBS['196339c0bade07c3b11aa8c2646d8183'] = [
    (0xa5baf8, 21, 'aa1303e0',
     'Install host allocator in x19'),
]

# SOTM_NULLGUARD_V1
CUTS['196339c0bade07c3b11aa8c2646d8183'] = list(CUTS.get('196339c0bade07c3b11aa8c2646d8183', [])) + [(20293184, '015d40f9', '080500b4', 'SOTM nullable object guard'), (20293188, '9fc8ff97', '015d40f9', 'SOTM nullable object guard'), (20293192, '742702f0', '9ec8ff97', 'SOTM nullable object guard'), (20293196, '94c21091', '742702f0', 'SOTM nullable object guard'), (20293200, '801a40bd', '94c21091', 'SOTM nullable object guard'), (20293204, '0140201e', '801a40bd', 'SOTM nullable object guard'), (20293208, '200200b4', '0140201e', 'SOTM nullable object guard'), (20293212, '683a40b9', '000200b4', 'SOTM nullable object guard'), (20293216, '0140201e', '683a40b9', 'SOTM nullable object guard')]
