import React from 'react'

const Logo = ({width}) => {
  return (
    <div>
        <a href='/'><img src='/logo.webp' alt='ClearFeed' className='invert-100' width={width} /></a>
    </div>
  )
}

export default Logo