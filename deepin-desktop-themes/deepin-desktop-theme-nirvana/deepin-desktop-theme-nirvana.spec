%global debug_package %{nil}

Name:           deepin-desktop-theme-nirvana
Version:        1.1.32
Release:        1%{?dist}
Summary:        Nirvana theme for the Deepin desktop
License:        CC-BY-4.0 AND CC0-1.0
URL:            https://github.com/linuxdeepin/deepin-desktop-theme
Source0:        %{url}/archive/%{version}/deepin-desktop-theme-%{version}.tar.gz
BuildArch:      noarch

Requires:       deepin-desktop-theme-common = %{version}-%{release}
Requires:       deepin-icon-theme
Requires:       deepin-wallpapers

%description
The Nirvana global theme provides the Nirvana theme definition, icon set and
DSG symbolic icons for the DDE desktop.

%prep
%autosetup -n deepin-desktop-theme-%{version}

%build
# Data-only theme package.

%install
install -d %{buildroot}%{_datadir}/deepin-themes
cp -a nirvana/deepin-themes/nirvana %{buildroot}%{_datadir}/deepin-themes/
install -d %{buildroot}%{_datadir}/dsg/icons
cp -a nirvana/dsg-icons/nirvana %{buildroot}%{_datadir}/dsg/icons/
install -d %{buildroot}%{_datadir}/icons
cp -a nirvana/icons/nirvana %{buildroot}%{_datadir}/icons/

%files
%license LICENSES
%doc README.md README.zh_CN.md
%{_datadir}/deepin-themes/nirvana/
%{_datadir}/dsg/icons/nirvana/
%{_datadir}/icons/nirvana/

%changelog
* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 1.1.32-1
- Initial Fedora package split from deepin-desktop-theme.
