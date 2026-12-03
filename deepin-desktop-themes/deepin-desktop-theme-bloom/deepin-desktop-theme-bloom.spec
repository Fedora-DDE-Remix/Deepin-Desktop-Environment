%global debug_package %{nil}

Name:           deepin-desktop-theme-bloom
Version:        1.1.32
Release:        1%{?dist}
Summary:        Bloom theme for the Deepin desktop
License:        CC-BY-4.0 AND CC0-1.0
URL:            https://github.com/linuxdeepin/deepin-desktop-theme
Source0:        %{url}/archive/%{version}/deepin-desktop-theme-%{version}.tar.gz
BuildArch:      noarch

Requires:       deepin-desktop-theme-common = %{version}-%{release}
Requires:       deepin-icon-theme
Requires:       deepin-wallpapers

%description
The Bloom global theme provides the Bloom theme definition and the matching
DSG symbolic icon sets for the DDE desktop.

%prep
%autosetup -n deepin-desktop-theme-%{version}

%build
# Data-only theme package.

%install
install -d %{buildroot}%{_datadir}/deepin-themes
cp -a bloom/deepin-themes/bloom %{buildroot}%{_datadir}/deepin-themes/
install -d %{buildroot}%{_datadir}/dsg/icons
cp -a bloom/dsg-icons/bloom %{buildroot}%{_datadir}/dsg/icons/
cp -a bloom/dsg-icons/bloom-dark %{buildroot}%{_datadir}/dsg/icons/
cp -a bloom/dsg-icons/bloom-classic %{buildroot}%{_datadir}/dsg/icons/
cp -a bloom/dsg-icons/bloom-classic-dark %{buildroot}%{_datadir}/dsg/icons/

%files
%license LICENSES
%doc README.md README.zh_CN.md
%{_datadir}/deepin-themes/bloom/
%{_datadir}/dsg/icons/bloom/
%{_datadir}/dsg/icons/bloom-dark/
%{_datadir}/dsg/icons/bloom-classic/
%{_datadir}/dsg/icons/bloom-classic-dark/

%changelog
* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 1.1.32-1
- Initial Fedora package split from deepin-desktop-theme.
