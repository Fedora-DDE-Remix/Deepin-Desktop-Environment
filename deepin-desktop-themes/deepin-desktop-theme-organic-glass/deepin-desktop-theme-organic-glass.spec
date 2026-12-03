%global debug_package %{nil}

Name:           deepin-desktop-theme-organic-glass
Version:        1.1.32
Release:        1%{?dist}
Summary:        Organic Glass theme for the Deepin desktop
License:        CC-BY-4.0 AND CC0-1.0
URL:            https://github.com/linuxdeepin/deepin-desktop-theme
Source0:        %{url}/archive/%{version}/deepin-desktop-theme-%{version}.tar.gz
BuildArch:      noarch

Requires:       deepin-desktop-theme-common = %{version}-%{release}
Requires:       deepin-icon-theme
Requires:       deepin-wallpapers

%description
The Organic Glass global theme provides the Organic Glass theme definition,
icon set and DSG symbolic icons for the DDE desktop.

%prep
%autosetup -n deepin-desktop-theme-%{version}

%build
# Data-only theme package.

%install
install -d %{buildroot}%{_datadir}/deepin-themes
cp -a organic-glass/deepin-themes/organic-glass %{buildroot}%{_datadir}/deepin-themes/
install -d %{buildroot}%{_datadir}/dsg/icons
cp -a organic-glass/dsg-icons/organic-glass %{buildroot}%{_datadir}/dsg/icons/
install -d %{buildroot}%{_datadir}/icons
cp -a organic-glass/icons/organic-glass %{buildroot}%{_datadir}/icons/

%files
%license LICENSES
%doc README.md README.zh_CN.md
%{_datadir}/deepin-themes/organic-glass/
%{_datadir}/dsg/icons/organic-glass/
%{_datadir}/icons/organic-glass/

%changelog
* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 1.1.32-1
- Initial Fedora package split from deepin-desktop-theme.
