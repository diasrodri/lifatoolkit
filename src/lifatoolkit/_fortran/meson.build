py.install_sources(['__init__.py'], subdir: 'lifatoolkit/_fortran')

md_core_source = custom_target(
  '_md_coremodule.c',
  input: ['md_core.f90'],
  output: ['_md_coremodule.c', '_md_core-f2pywrappers.f'],
  command: [
    py, '-m', 'numpy.f2py', '@INPUT@',
    '-m', '_md_core',
    '--lower', '--build-dir', '@OUTDIR@',
    '--backend', 'meson', '--quiet',
  ],
)


py.extension_module(
  '_md_core',
  ['md_core.f90', md_core_source, fortranobject_c],
  c_args: ['-I' + incdir_numpy, '-I' + incdir_f2py],
  dependencies: [py_dep],
  install: true,
  subdir: 'lifatoolkit/_fortran',
)
