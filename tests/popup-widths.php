<?php
/** Executable contract coverage without a WordPress database. */
define( 'ABSPATH', __DIR__ );
require __DIR__ . '/../panda-seasons/includes/class-panda-seasons-contract.php';
function absint( $value ) { return abs( (int) $value ); }
$meta = array( '_ps_popup_width' => 1200 );
function get_post_meta( $id, $key, $single ) { global $meta; return $meta[ $key ] ?? ''; }
function expect_width( $actual, $expected ) {
	if ( $actual !== $expected ) throw new RuntimeException( var_export( array( $actual, $expected ), true ) );
}
foreach ( array( '700' => '700px', ' 90% ' => '90%', '720PX' => '720px', '75,5%' => '75.5%', '100%' => '100%', '1000.25px' => '1000.25px' ) as $input => $expected ) expect_width( Panda_Seasons_Contract::popup_width( $input ), $expected );
foreach ( array( '0', '0.001px', '-50px', '101%', '1e3px', 'auto', '90vw', '700px;color:red', 'calc(100% - 1px)', array(), '' ) as $input ) expect_width( Panda_Seasons_Contract::popup_width( $input, 'previous' ), 'previous' );
expect_width( Panda_Seasons_Contract::popup_widths( 1 ), array( 'desktop' => '1200px', 'tablet' => '1200px', 'mobile' => '1200px' ) );
$meta['_ps_popup_width_desktop'] = '90%';
$meta['_ps_popup_width_tablet'] = '650px';
expect_width( Panda_Seasons_Contract::popup_widths( 1 ), array( 'desktop' => '90%', 'tablet' => '650px', 'mobile' => '90%' ) );
foreach ( array( 'desktop', 'tablet', 'mobile' ) as $device ) if ( ! in_array( 'popup_width_' . $device, Panda_Seasons_Contract::calendar_meta(), true ) ) throw new RuntimeException( 'Width missing from template transport' );
echo "Popup width validation, legacy fallback and transport checks passed.\n";
