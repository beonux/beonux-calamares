# Maintainer: Sebastien Rousseau <contact@beonux.com>
pkgname=beonux-calamares
pkgver=0.0.1
pkgrel=1
pkgdesc='Beonux OS graphical installer configuration, hardware detection, and Dusk branding for Calamares'
arch=('any')
url='https://github.com/beonux/beonux-calamares'
license=('MIT')
depends=(
    'bash'
    'calamares'
    'polkit'
)

package() {
    cd "$startdir"
    make install DESTDIR="$pkgdir"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
