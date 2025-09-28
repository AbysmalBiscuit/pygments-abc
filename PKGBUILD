# Maintainer: Lev Velykoivanenko <velykoivanenko.lev@gmail.com>
# Contributor:
pkgname=python-pygments-abc
pkgver=1.0.0
pkgrel=1
pkgdesc="ABC color scheme for pygments."
arch=("any")
url="https://www.github.com/AbysmalBiscuit/pygments-abc"
license=('GPL')
depends=("python" "python-pygments")
makedepends=("perl")
source=("file://pygments_abc/abc.py")
sha256sums=("36ec6c2e6dee88bb4480978f7bb1ba3030776a9129fabef28f2734f590c754e6")

package() {
    python_version=$(pacman -Q python | perl -pe 's:.* (\d\.\d).*:\1:')
    pygments_styles_dir="usr/lib/python${python_version}/site-packages/pygments/styles"
    cd "${pkgdir}"
    mkdir -p "./${pygments_styles_dir}"

    cp "${srcdir}/sdc.py" "${pkgdir}/${pygments_styles_dir}/"
}
