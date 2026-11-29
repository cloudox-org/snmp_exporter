%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name:    snmp_exporter
Version: 0.31.0
Release: 1%{?dist}
Summary: Prometheus exporter for SNMP metrics
License: ASL 2.0
URL:     https://github.com/prometheus/snmp_exporter

Source0: https://github.com/prometheus/snmp_exporter/releases/download/v%{version}/%{name}-%{version}.linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Exporter that exposes information gathered from SNMP for use by the
Prometheus monitoring system.

%prep
%setup -q -n %{name}-%{version}.linux-amd64

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 640 snmp.yml %{buildroot}%{_sysconfdir}/prometheus/snmp.yml

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service
%config(noreplace) %attr(640, -, %{group})%{_sysconfdir}/prometheus/snmp.yml

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.31.0-1
- Update to 0.31.0
- Publish RPMs as GitHub release assets instead of copying them over SSH
- BREAKING: Regenerating snmp.yml with the generator now maps enum lookup columns
  to human-readable string labels by default; opt out per metric/lookup with type: gauge
- BREAKING: The generator now drops tables whose index type cannot be rendered as a
  label (e.g. DateAndTime, Bits) and fails when a chained lookup promotes such a type
- Building from source now requires Go 1.26 or newer
- [FEATURE] Add DISPLAY-HINT support for SNMP OctetString formatting #1549
- [FEATURE] Add ParseFloatString type override #1678
- [CHANGE] Map enum lookup columns to human-readable string labels #1624
- [CHANGE] generator: Handle net-snmp 5.9.5.x changes to struct tclist #1550
- [CHANGE] generator: Update Docker base image to Debian Trixie #1635
- [CHANGE] generator: Reject index types the collector cannot render #1653
- [CHANGE] Update minimum Go version to 1.26 #1708
- [ENHANCEMENT] Apply scale and offset during applyRegexExtracts #1580
- [ENHANCEMENT] Docker: Added consistent opencontainer image labels #1581
- [ENHANCEMENT] generator: Move generator output to repo root snmp.yml #1557
- [ENHANCEMENT] docs(generator): Document default EnumAsInfo enum label behavior #1634
- [ENHANCEMENT] Update docs on where to get APC MIBs #1600
- [ENHANCEMENT] Add git and patch to RHEL installation command #1609
- [ENHANCEMENT] generator: Map String64 textual convention to DisplayString #1674
- [ENHANCEMENT] generator: Publish snmp-generator Docker image via promci #1645
- [ENHANCEMENT] generator: Retry MIB downloads on all errors #1702
- [ENHANCEMENT] Use upstream default DOCKER_ARCHS #1703
- [ENHANCEMENT] docs: Add practical SNMP config samples #1661
- [ENHANCEMENT] Update gosnmp to 1.47.0 #1667 #1699 #1716
- [BUGFIX] Ensure memory isolation for WalkParams.Retries per module #1598
- [BUGFIX] Fix multiple dynamic filters on the same OID overriding each other #1625
- [BUGFIX] Fix IPv6 bracket handling in target parsing #1588
- [BUGFIX] Treat empty environment variables as set during expansion #1626
- [BUGFIX] Also error when env var in config is prefixed or suffixed #1500
- [BUGFIX] Reject empty module query parameter #1629
- [BUGFIX] Sanitize index-derived label values to valid UTF-8 #1646
- [BUGFIX] Report total scrape duration in scrape canceled errors #1715
- [BUGFIX] generator: Only rewrite 1x: hint to PhysAddress48 for fixed size 6 #1648
- [BUGFIX] Handle hex.DecodeString error for SNMPv3 EngineID #1591
- [BUGFIX] Use comma-ok type assertion and length guard in parseNtpTimestamp #1590
- [BUGFIX] generator: Close output file to prevent fd leak #1592
- [BUGFIX] generator: Fix Synology MIB file download link #1615
- [BUGFIX] generator: Fix generator publish #1608
- [BUGFIX] generator: Fetch Eltex MIBs from prometheus-community/snmp #1628
- snmp.yml: Add branchTable to servertech_sentry3 module #1554
- snmp.yml: Update Sentry3-MIB #1555 and improve Sentry4-MIB module #1560
- snmp.yml: Update Eltex MIBs #1564 #1573 #1628 and Mikrotik MIBs #1582
- snmp.yml: Add DELL-RAC-MIB #1566 and patch SYNOLOGY-SMART-MIB #1574
- snmp.yml: Add Synology diskID, diskName, diskRole overrides #1603
- snmp.yml: Regenerate with enum lookup string labels #1624
- snmp.yml: Mirror Dell MIBs and update APC PowerNet-MIB to 4.6.0 #1659
- snmp.yml: Use ParseFloatString in example modules #1678
- snmp.yml: Add missing Synology system metrics #1681
- snmp.yml: Add apcats module for APC/Schneider ATS devices #1692
- snmp.yml: Add Synology iSCSI DisplayString overrides #1707
* Wed Jun 10 2026 Ivan Garcia <igarcia@cloudox.org> - 0.30.1-1
- Initial packaging for the 0.30.1 branch
