%global debug_package %{nil}

Name:           deepin-wallpapers
Version:        1.7.28
Release:        1%{?dist}
Summary:        Deepin desktop wallpapers
License:        CC-BY-4.0
URL:            https://github.com/linuxdeepin/deepin-wallpapers
Source0:        %{url}/archive/%{version}/deepin-wallpapers-%{version}.tar.gz
BuildArch:      noarch

%description
Deepin wallpapers provides the static desktop and solid-colour wallpapers
referenced by the Deepin desktop themes.  The optional live-wallpaper videos
are not included.

%prep
%autosetup -n deepin-wallpapers-%{version}

%build
# Data-only wallpaper package.

%install
install -d %{buildroot}%{_datadir}/wallpapers
cp -a deepin %{buildroot}%{_datadir}/wallpapers/
cp -a deepin-solidwallpapers %{buildroot}%{_datadir}/wallpapers/
cp -a deepin/platform/deepin/. %{buildroot}%{_datadir}/wallpapers/deepin/
rm -rf %{buildroot}%{_datadir}/wallpapers/deepin/platform

%files
%license LICENSE LICENSES
%doc README.md README.zh_CN.md
%dir %{_datadir}/wallpapers
%{_datadir}/wallpapers/deepin/
%{_datadir}/wallpapers/deepin-solidwallpapers/

%changelog
* Thu Dec 03 2026 mozixun <mozixun@fedoraproject.org> - 1.7.28-1
- Initial Fedora package with the static Deepin wallpapers.
