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
sha256sums=("3088995f486e2a698014922f888b352c08d5a5516a86655a6a21e478710dac6a")

package() {
    python_version=$(pacman -Q python | perl -pe 's:.* (\d\.\d).*:\1:')
    pygments_styles_dir="usr/lib/python${python_version}/site-packages/pygments/styles"
    cd "${pkgdir}"
    mkdir -p "./${pygments_styles_dir}"

    cp "${srcdir}/sdc.py" "${pkgdir}/${pygments_styles_dir}/"
}
