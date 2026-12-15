Name:           zerotier-one
Version:        1.16.0
Release:        1
Summary:        ZeroTier network virtualization daemon
License:        Apache-2.0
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
ZeroTier creates peer to peer networks providing enterprise grade capabilities and ease of use.

Note: Installing this application does not enable the service. Please run `systemctl start zerotier-one` when you wish to enable the zerotier network.

# This description section includes metadata for SailfishOS:Chum, see
# https://github.com/sailfishos-chum/main/blob/main/Metadata.md
%if 0%{?_chum}
Title: ZeroTierOne (CLI)
Type: console-application
DeveloperName: Zerotier
PackagedBy: Sharks
Categories:
 - Network
Custom:
  Repo: https://github.com/sharks-dev/zerotier-one
PackageIcon: https://github.com/zerotier/ZeroTierOne/raw/010c4b0d648c9c860c2b50c9e695339a795412e7/artwork/AppIcon_90x90.png
Links:
  Homepage: https://github.com/sharks-dev/zerotier-one
  Bugtracker: https://github.com/sharks-dev/zerotier-one/issues
%endif

%prep
%setup -q -n %{name}-%{version}/ZeroTierOne
mkdir -p rustybits/.cargo
cp -a ../vendor rustybits/
cp -f ../.cargo/config.toml rustybits/.cargo/config.toml

%build
export CARGO_NET_OFFLINE=true
%make_build ZT_SSO_SUPPORTED=0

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
