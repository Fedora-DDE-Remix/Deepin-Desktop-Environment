%global debug_package %{nil}

Name:           deepin-desktop-theme-common
Version:        1.1.32
Release:        1%{?dist}
Summary:        Common DSG icons for Deepin desktop themes
License:        CC-BY-4.0 AND CC0-1.0
URL:            https://github.com/linuxdeepin/deepin-desktop-theme
Source0:        %{url}/archive/%{version}/deepin-desktop-theme-%{version}.tar.gz
BuildArch:      noarch

%description
The common Deepin desktop theme files provide the DSG symbolic icons shared
by the individual Deepin global themes.

%prep
%autosetup -n deepin-desktop-theme-%{version}

%build
# Data-only theme package.

%install
install -d %{buildroot}%{_datadir}/dsg/icons
install -d %{buildroot}%{_datadir}/deepin-themes
cp -a icons/*.dci %{buildroot}%{_datadir}/dsg/icons/

%files
%license LICENSES
%doc README.md README.zh_CN.md
%dir %{_datadir}/dsg/icons
%{_datadir}/dsg/icons/*.dci
%dir %{_datadir}/deepin-themes

%changelog
* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 1.1.32-1
- Initial Fedora package split from deepin-desktop-theme.
