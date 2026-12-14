Name:           zerotier-one
Version:        0
Release:        1
Summary:        ZeroTier network virtualization daemon
License:        BSL-1.1
URL:            https://www.zerotier.com/
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(openssl)
BuildRequires:  openssl-devel
BuildRequires:  systemd
BuildRequires:  cargo
BuildRequires:  rust

%description
ZeroTier creates peer to peer networks providing enterprise grade
capabilities and ease of use.

%prep
%setup -q -n %{name}-%{version}/ZeroTierOne
mkdir -p rustybits/.cargo
cp -a ../vendor rustybits/
cp -f ../.cargo/config.toml rustybits/.cargo/config.toml

%build
export CARGO_NET_OFFLINE=true
%ifarch aarch64
cat <<'EOF' > %{_builddir}/cc-i686-wrapper.sh
#!/bin/sh
args=""
for arg in "$@"; do
  case "$arg" in
    -m32|-march=i686) ;;
    *) args="$args \"$arg\"" ;;
  esac
done
eval exec cc $args
EOF
chmod +x %{_builddir}/cc-i686-wrapper.sh
export CC_i686_unknown_linux_gnu="%{_builddir}/cc-i686-wrapper.sh"
%endif
%make_build

%install
%make_install DESTDIR=%{buildroot}
install -d %{buildroot}%{_unitdir}
install -m 0644 debian/zerotier-one.service %{buildroot}%{_unitdir}/zerotier-one.service

%files
%license LICENSE.txt
%{_unitdir}/zerotier-one.service
%{_sbindir}/zerotier-one
%{_sbindir}/zerotier-cli
%{_sbindir}/zerotier-idtool
%{_mandir}/man8/zerotier-one.8.gz
%{_mandir}/man1/zerotier-cli.1.gz
%{_mandir}/man1/zerotier-idtool.1.gz
%dir %{_localstatedir}/lib/zerotier-one
%{_localstatedir}/lib/zerotier-one/zerotier-one.te
%{_localstatedir}/lib/zerotier-one/zerotier-one
%{_localstatedir}/lib/zerotier-one/zerotier-cli
%{_localstatedir}/lib/zerotier-one/zerotier-idtool
