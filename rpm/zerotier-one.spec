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
BuildRequires:  openssl-devel
BuildRequires:  systemd
BuildRequires:  cargo
BuildRequires:  rust

%description
ZeroTier creates peer to peer networks providing enterprise grade
capabilities and ease of use.

%prep
%setup -q -n %{name}-%{version}

%build
export PATH="/usr/bin:$PATH"
cargo --version
rustc --version
%make_build -C ZeroTierOne

%install
%make_install -C ZeroTierOne DESTDIR=%{buildroot}
install -d %{buildroot}%{_unitdir}
install -m 0644 ZeroTierOne/debian/zerotier-one.service %{buildroot}%{_unitdir}/zerotier-one.service

%post
%systemd_post zerotier-one.service

%preun
%systemd_preun zerotier-one.service

%postun
%systemd_postun_with_restart zerotier-one.service

%files
%license ZeroTierOne/LICENSE.txt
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
