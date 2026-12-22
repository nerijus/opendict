# Build OpenDict for Windows with PyInstaller
#
# Run on Windows from any directory:
#
#   pip install -r win32/requirements.txt
#   python win32/build.py
#
# The result is dist/OpenDict and dist/OpenDict-<version>-win64.zip

import os
import shutil
import sys

import PyInstaller.__main__
import polib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'dist')
APP = os.path.join(DIST, 'OpenDict')

sys.path.insert(0, ROOT)
from lib import info


def buildExe():
    """Make OpenDict.exe and the libraries it needs"""

    PyInstaller.__main__.run([
        os.path.join(ROOT, 'opendict.py'),
        '--name', 'OpenDict',
        '--windowed',
        '--noconfirm',
        '--clean',
        '--icon', os.path.join(ROOT, 'win32', 'opendict.ico'),
        '--paths', ROOT,
        '--exclude-module', 'numpy',
        '--distpath', DIST,
        '--workpath', os.path.join(ROOT, 'build'),
        '--specpath', os.path.join(ROOT, 'build')])


def copyData():
    """Copy data files next to the executable, see GLOBAL_HOME in info.py"""

    shutil.copytree(os.path.join(ROOT, 'pixmaps'),
                    os.path.join(APP, 'pixmaps'),
                    ignore=shutil.ignore_patterns('SVG'))

    for name in ('copying.html', 'README.txt', 'AUTHORS.txt'):
        shutil.copy(os.path.join(ROOT, name), APP)


def buildTranslations():
    """Compile translations"""

    poDir = os.path.join(ROOT, 'po')

    for name in sorted(os.listdir(poDir)):
        lang, ext = os.path.splitext(name)
        if ext != '.po':
            continue

        moDir = os.path.join(APP, 'po', lang, 'LC_MESSAGES')
        os.makedirs(moDir)
        polib.pofile(os.path.join(poDir, name)).save_as_mofile(
            os.path.join(moDir, 'opendict.mo'))


def main():
    buildExe()
    copyData()
    buildTranslations()

    archive = os.path.join(DIST, 'OpenDict-%s-win64' % info.VERSION)
    print(shutil.make_archive(archive, 'zip', DIST, 'OpenDict'))


if __name__ == '__main__':
    main()
